import os
from typing_extensions import Literal
import openai
from pydantic import BaseModel
from typing import TypeVar
import ollama
import re
import ast


class VibesortResponse(BaseModel):
    sorted_array: list[int]


class VibesortRequest(BaseModel):
    array: list[int]
    order: Literal["asc", "desc"] = "asc"

Provider = Literal["openAI","ollama"]


def vibesort(array: list[int], mode:Provider = 'openAI') -> VibesortResponse:
    if mode is 'openAI':
        return structured_output(
            content=VibesortRequest(array=array).model_dump_json(),
            response_format=VibesortResponse,
        ).sorted_array
    if mode is 'ollama':
        return structured_output_local(
            content=VibesortRequest(array=array).model_dump_json(),
        )


T = TypeVar("T", bound=BaseModel)


def structured_output(
    content: str,
    response_format: T,
    model: str = "gpt-4.1-mini",
) -> T:
    api_key = os.environ["OPENAI_API_KEY"]
    client = openai.OpenAI(api_key=api_key)

    response = client.beta.chat.completions.parse(
        model=model,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": content,
                    },
                ],
            }
        ],
        response_format=response_format,
    )
    response_model = response.choices[0].message.parsed
    return response_model

def structured_output_local(content: str,
    model: str = "gpt-oss:20b"
) -> T:
    #Heartbreakingly ollama doesn't yet support formats other than JSON and it dreams up a new format for this JSON every time.
    #So just dig through the JSON looking for anything that might be an array.
    #Technically it might fail at this so just loop until it coughs up an array.
    while True:
        try:
            content  = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": content}],
            stream=False).message.content
            array_as_string = re.search(r'\[.*?\]', content).group(0)       
            array_as_fmt = ast.literal_eval(array_as_string)
            return array_as_fmt
        except:
            continue