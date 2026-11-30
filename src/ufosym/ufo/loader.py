"""Load trusted UFO models without polluting the main Python process."""
from dataclasses import dataclass
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from ._errors import format_import_error
from .particles import Particle
from .vertices import Vertex


class UFOError(RuntimeError):
    """A UFO could not be loaded or validated."""


@dataclass(frozen=True)
class UFOModel:
    path: Path
    particles: tuple[Particle, ...]
    vertices: tuple[Vertex, ...]


def load_ufo(path: str | Path, *, trusted: bool = False) -> UFOModel:
    path = Path(path).expanduser().resolve()
    for filename in ("__init__.py", "particles.py", "vertices.py"):
        if not (path / filename).is_file():
            raise UFOError(f"Missing UFO file: {path / filename}")
    if not trusted:
        raise UFOError("UFO imports execute Python code. Load trusted models only.")

    worker = Path(__file__).with_name("_worker.py")
    with tempfile.TemporaryDirectory(prefix="ufosym-") as tmp:
        output = Path(tmp) / "model.json"
        try:
            result = subprocess.run(
                [sys.executable, "-B", str(worker), str(path), str(output)],
                cwd=tmp, capture_output=True, text=True, timeout=60,
            )
            if result.returncode != 0:
                raise UFOError(format_import_error(result.stderr, path))
            data = json.loads(output.read_text(encoding="utf-8"))
        except subprocess.TimeoutExpired as exc:
            raise UFOError("UFO import timed out.") from exc
        except (OSError, ValueError) as exc:
            raise UFOError(f"Could not read UFO: {exc}") from exc

    particles = tuple(Particle(**p) for p in data["particles"])
    vertices = tuple(Vertex(v["name"], tuple(v["particles"]), tuple(v["couplings"]))
                     for v in data["vertices"])
    names = {p.name for p in particles}
    if len(names) != len(particles):
        raise UFOError("Duplicate particle names in UFO.")
    for v in vertices:
        missing = set(v.particles) - names
        if missing:
            raise UFOError(f"Unknown particles in {v.name}: {sorted(missing)}")
    return UFOModel(path, particles, vertices)
