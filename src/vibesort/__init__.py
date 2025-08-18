from . import ai


def vibesort(arr: list[int], model: str = "gpt-5-mini") -> list[int]:
    return ai.vibesort(arr, model)
