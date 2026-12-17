import json
from functools import singledispatch
from pathlib import Path

from app.core.resource_pack import ResourcePackVersion


class PackMeta:
    def __init__(self, name: str, namespace: str, description: str, rp_version: ResourcePackVersion, dp_version: ResourcePackVersion, rp_path: Path, dp_path: Path):
        self.name = name
        self.namespace = namespace
        self.description = description
        self.rp_version = rp_version
        self.dp_version = dp_version
        self.rp_path = rp_path
        self.dp_path = dp_path


def move_audio(source: Path, destination: Path):
    source.rename(destination)

# def write_json(data: dict, path: Path):
#     with open(path, "w") as f:
#         json.dump(data, f, indent=4)

@singledispatch
def write_json(data, other):
    raise NotImplementedError(f"Unsupported type: {type(data)}, {type(other)}")

@write_json.register
def _(path: Path, data: dict): # handle standard writes, if the path is the first argument then it's just one file.
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

@write_json.register # handle special cases, if the first (and only) argument is a
def _(writes: list): # comes in as a list of lists of file path and JSON pairs
    pass

def build_folder_structure(structure: list):
    for i in structure:
        if isinstance(i, Path):
            i.mkdir(parents=True, exist_ok=True)
        else:
            raise TypeError("Not a Path")