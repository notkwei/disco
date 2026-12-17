from enum import Enum
from pathlib import Path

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


		tasklist.append({
			"description": "Generate pack.mcmeta",
			 "task": [
				 partial(app.utils.write_json,
					rp_path / "pack.mcmeta",
					{"pack": {"description": self.meta.description,
						"min_format": [84, 0],
						"max_format": [97, 1]}
					}
				 )
			 ]
		})

		tasklist.append(
			{"description": "Build Folder Structure",
			 "task":
			 	partial(
					app.utils.build_folder_structure([
						Path(f"{self.rp_path}/assets/{self.meta.namespace}/sounds/records"),
					 	Path(f"{self.rp_path}/assets/{self.meta.namespace}/models/item"),
					 	Path(f"{self.rp_path}/assets/{self.meta.namespace}/textures/item")
					])
				)
			 }
		)

		custom_model_data: dict = \
			{"model": {
				"type": "select",
				"property": "custom_model_data",
				"fallback": {
					"type": "model",
					"model": "item/music_disc_wait"
				},
				"cases": []
				}
			}

		sounds_json = {}

		item_json_list: list = []

		for track in self.tracklist:
			sounds_json["music_disc." + track.id] = {"sounds": [{"name": self.meta.namespace + ":records/" + track.id, "stream": True}]}
			custom_model_data["model"]["cases"].append({"when": f"music_disc_{track.id}","model": {"type": "model","model": f"{self.meta.namespace + ":item/music_disc_" + track.id}"}})
			item_json = {"parent": "item/generated", "textures": {"layer0": self.meta.namespace + ":item/" + track.id}}

			item_json_list.append([self.meta.rp_path / "assets" / self.meta.namespace / "models" / "item" / f"music_disc_{track.id}.json", item_json])

		tasklist.append({
			"description": "Write item definitions",
			"task":
				partial(
					app.utils.write_json(item_json_list)
				)
		})

		tasklist.append({
			"description": "Write sounds.json",
			"task":
				partial(
					app.utils.write_json(sounds_json, self.meta.rp_path / "assets" / self.meta.namespace / "sounds.json")
				)
		})

		tasklist.append({
			"description": "Write custom model data",
			"task":
				partial(
					app.utils.write_json(custom_model_data, self.meta.rp_path / "assets" / "minecraft" / "items" / "music_disc_wait.json")
				)
		})

		return tasklist


	def build_pack(self):
		if self.version == ResourcePackVersion.V88_0:
			self.__tasklist_v88_0()


