import re


def snake(name: str) -> str: 
    return re.sub("[^a-z0-9]+","_",name.lower()).strip("_")

