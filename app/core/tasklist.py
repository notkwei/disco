from enum import Enum


class FileType(Enum):
    AUDIO = 1
    TEXTURE = 2
    FOLDER = 3
    JSON = 4
    MIXED = 5

class ActionType(Enum):
    MOVE = 1
    COPY = 2
    CREATE = 3


class Task:
    def __init__(self):
        pass

class FolderTask(Task):
    def __init__(self):
        super().__init__()



class FileTask(Task):
    def __init__(self, fileType: FileType, actonType: ActionType):
        super().__init__()



class Tasklist:
    def __init__(self):
        pass

    def run(self):
        pass