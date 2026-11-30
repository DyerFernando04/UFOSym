"""Particle records independent of the original UFO."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Particle:
    name: str
    antiname: str
    pdg: int
    spin: int
    color: int
    charge: float
    mass: str
    width: str
    goldstone: bool

    @property
    def self_conjugate(self) -> bool:
        return self.name == self.antiname

    @property
    def ghost(self) -> bool:
        return self.spin == -1
