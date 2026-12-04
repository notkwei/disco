from enum import Enum

import app.core.tasklist
from app.utils import PackMeta
from functools import partial


class ResourcePackVersion(Enum):
	V34 = 1
	V88_0 = 2


class ResourcePack:
	
	def __init__(self, tracklist, meta: PackMeta):
		self.version = meta.rp_version
		self.tracklist = tracklist

		self.rp_path = meta.rp_path

		self.meta = meta




	def __tasklist_v88_0(self):
		rp_path = self.meta.rp_path
		tasklist: list = []


		tasklist.append(
			{"description": "Generate pack.mcmeta",
			 "task":
				 partial(app.utils.write_json,
					rp_path / "pack.mcmeta",
					{"pack": {"description": self.meta.description,
						"min_format": [84, 0],
						"max_format": [97, 1]}
					}
				 )
			 }
		)
		tasklist.append()


	def build_pack(self):
		if self.version == ResourcePackVersion.V88_0:
			self.__tasklist_v88_0()


