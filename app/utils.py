import json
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

def write_json(path: Path, data: dict):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def build_folder_structure(structure: list):
    pass