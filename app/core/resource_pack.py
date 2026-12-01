from enum import Enum

import app.core.tasklist

class ResourcePackVersion(Enum):
	V34 = 1
	V88_0 = 2




class ResourcePack:
	
	def __init__(self, tracklist, version: ResourcePackVersion):
		self.version = version
		self.tracklist = tracklist

		# you're gonna build a tasklist thing, as functions inside this class. One idea I initially had was to use one big function with a few if... else variables, but I think the best way would be to make each its own function and use a lambda (from kotlin) or smth.


