import hashlib
from typing import Self
from math import sqrt

# Classe que representa a coordenada de um corpo celeste no espaço
class Position:
    def __init__(self, key: str):
        digest = hashlib.sha256(key.encode()).digest()
        self.x = int.from_bytes(digest[0:8], 'big') % 10_000
        self.y = int.from_bytes(digest[8:16], 'big') % 10_000
        self.z = int.from_bytes(digest[16:24], 'big') % 10_000

    @staticmethod
    def dist(a: Self, b: Self) -> int:
        return int(sqrt((a.x - b.x)**2 + (a.y - b.y)**2 + (a.z - b.z)**2))
