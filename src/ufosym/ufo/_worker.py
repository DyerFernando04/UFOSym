"""Import a trusted UFO in a separate Python process."""
import importlib.util
import json
from pathlib import Path
import sys


def parameter_name(parameter):
    return str(getattr(parameter, "name", parameter))


def extract(path):
    name = "_ufosym_input"
    sys.path.insert(0, str(path))
    spec = importlib.util.spec_from_file_location(
        name, path / "__init__.py",
        submodule_search_locations=[str(path)],
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot import UFO: {path}")
    model = importlib.util.module_from_spec(spec)
    sys.modules[name] = model
    spec.loader.exec_module(model)

    particles = []
    for p in model.all_particles:
        particles.append({
            "name": p.name,
            "antiname": p.antiname,
            "pdg": int(p.pdg_code),
            "spin": int(p.spin),
            "color": int(p.color),
            "charge": float(p.charge),
            "mass": parameter_name(p.mass),
            "width": parameter_name(p.width),
            "goldstone": any(bool(getattr(p, key, False)) for key in (
                "goldstone", "GoldstoneBoson", "goldstoneboson"
            )),
        })

    vertices = []
    for v in model.all_vertices:
        vertices.append({
            "name": v.name,
            "particles": [p.name for p in v.particles],
            "couplings": sorted({c.name for c in v.couplings.values()}),
        })
    return {"particles": particles, "vertices": vertices}


if __name__ == "__main__":
    path = Path(sys.argv[1])
    output = Path(sys.argv[2])
    output.write_text(json.dumps(extract(path)), encoding="utf-8")
