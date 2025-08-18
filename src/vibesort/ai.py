import os
from typing_extensions import Literal
import openai
import google.generativeai as genai
from pydantic import BaseModel
from typing import TypeVar
import json


class VibesortResponse(BaseModel):
    sorted_array: list[int]


class VibesortRequest(BaseModel):
    array: list[int]
    order: Literal["asc", "desc"] = "asc"


def vibesort(array: list[int], model: str = "gpt-5-mini") -> list[int]:
    return structured_output(
        content=VibesortRequest(array=array).model_dump_json(),
        response_format=VibesortResponse,
        model=model,
    ).sorted_array


T = TypeVar("T", bound=BaseModel)


def structured_output_openai(
    content: str,
    response_format: T,
    model: str = "gpt-5-mini",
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


def structured_output_gemini(
    content: str,
    response_format: T,
    model: str = "gemini-2.5-flash-lite",
) -> T:
    api_key = os.environ["GOOGLE_API_KEY"]
    genai.configure(api_key=api_key)
    
    simple_schema = {
        "type": "object",
        "properties": {
            "sorted_array": {
                "type": "array",
                "items": {"type": "integer"}
            }
        },
        "required": ["sorted_array"]
    }
    
    model_instance = genai.GenerativeModel(
        model_name=model,
        generation_config=genai.GenerationConfig(
            response_mime_type="application/json",
            response_schema=simple_schema
        )
    )
    
    response = model_instance.generate_content(content)
    
    response_json = json.loads(response.text)
    return response_format(**response_json)


def structured_output(
    content: str,
    response_format: T,
    model: str = "gpt-5-mini",
) -> T:
    match model:
        case m if m.startswith(("gpt", "o")):
            return structured_output_openai(content, response_format, model)
        case m if m.startswith("gemini"):
            return structured_output_gemini(content, response_format, model)
        case _:
            raise ValueError(f"{model} is not supported")
