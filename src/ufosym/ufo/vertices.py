"""Interaction records independent of the original UFO."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Vertex:
    name: str
    particles: tuple[str, ...]
    couplings: tuple[str, ...]
