from enum import Enum

class Tasklist(list):
    def __init__(self):
        super().__init__()

    def add_section(self, tasklist: list, description: str):
        self.append({"description": description, "tasklist": tasklist})
