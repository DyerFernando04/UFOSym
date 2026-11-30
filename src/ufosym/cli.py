"""Command-line interface for UFOSym."""
import argparse
from . import __version__
from .ufo import UFOError, load_ufo
from .symmetry import ConstraintError, SmithError, build_constraints, reconstruct_symmetry, charge_table


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ufosym", description="Reconstruct Abelian rephasing symmetries of UFO models.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command")
    inspect = commands.add_parser("inspect", help="Inspect a UFO model")
    inspect.add_argument("path", help="Path to the UFO directory")
    inspect.add_argument("--trust-ufo", action="store_true", help="Allow execution of trusted UFO Python code")
    inspect.add_argument("--particles", action="store_true", help="List particles")
    inspect.add_argument("--vertices", action="store_true", help="List vertices")
    constraints = commands.add_parser("constraints", help="Build integer rephasing constraints")
    constraints.add_argument("path", help="Path to the UFO directory")
    constraints.add_argument("--trust-ufo", action="store_true", help="Allow execution of trusted UFO Python code")
    constraints.add_argument("--matrix", action="store_true", help="Print the integer matrix")
    constraints.add_argument("--sources", action="store_true", help="Print the origin of every constraint row")
    for name, help_text in (("symmetry", "Reconstruct Abelian rephasing symmetries"),
                            ("charges", "List particle charges under reconstructed symmetries")):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("path", help="Path to the UFO directory")
        command.add_argument("--trust-ufo", action="store_true", help="Allow execution of trusted UFO Python code")
        if name == "symmetry":
            command.add_argument("--matrices", action="store_true", help="Show A, S, D and T")
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        model = load_ufo(args.path, trusted=args.trust_ufo)
    except UFOError as exc:
        parser.exit(1, f"ufosym: error: {exc}\n")
    if args.command in ("constraints", "symmetry", "charges"):
        try:
            system = build_constraints(model)
            if args.command != "constraints":
                result = reconstruct_symmetry(system.matrix)
                return print_symmetry(model, system, result, args)
        except (ConstraintError, SmithError) as exc:
            parser.exit(1, f"ufosym: error: {exc}\n")
        return print_constraints(model, system, args)
    print(f"Model: {model.path.name}")
    print(f"Particles: {len(model.particles)}")
    print(f"Vertices: {len(model.vertices)}")
    if args.particles:
        print("\nParticles:")
        for p in model.particles:
            print(f"  {p.name:15} PDG={p.pdg:8} anti={p.antiname:12} Q={p.charge:g} color={p.color} mass={p.mass} width={p.width}")
    if args.vertices:
        print("\nVertices:")
        for v in model.vertices:
            print(f"  {v.name}: {' '.join(v.particles)} [{', '.join(v.couplings)}]")
    return 0


def print_constraints(model, system, args):
    print(f"Model: {model.path.name}")
    print("Scope: physical BSM rephasings (SM PDGs fixed; ghosts and Goldstones omitted)")
    print("Couplings: generic (parameter values not evaluated)")
    print(f"Independent fields: {len(system.fields)}")
    print(f"Fixed particle entries: {len(system.fixed_particles)}")
    print(f"Excluded particle entries: {len(system.excluded_particles)}")
    print(f"Skipped auxiliary vertices: {len(system.skipped_vertices)}")
    print(f"Trivial vertices: {len(system.trivial_vertices)}")
    print(f"Matrix shape: {system.matrix.rows} x {system.matrix.cols}")
    print("\nColumns (1-based):")
    for i, field in enumerate(system.fields, 1):
        partner = field.representative.antiname
        print(f"  {i}: {field.name} (self-conjugate)" if field.self_conjugate else f"  {i}: {field.name} / {partner}")
    if args.matrix:
        print("\nA:")
        if system.matrix.rows == 0:
            print("  (no nontrivial constraints)")
        for i in range(system.matrix.rows):
            print("  " + " ".join(f"{int(v):3d}" for v in system.matrix.row(i)))
    if args.sources:
        print("\nRow sources (1-based):")
        for i, sources in enumerate(system.sources, 1):
            print(f"  Row {i}: {list(system.matrix.row(i - 1))}")
            for source in sources:
                if source.kind == "vertex":
                    print(f"    {source.name}: {' '.join(source.particles)} [{', '.join(source.couplings)}]")
                else:
                    print(f"    self-conjugate: {source.name}")
    return 0


def print_symmetry(model, system, result, args):
    print(f"Model: {model.path.name}")
    print("Scope: physical BSM rephasings (SM PDGs fixed; ghosts and Goldstones omitted)")
    print("Couplings: generic (parameter values not evaluated)")
    print(f"Independent fields: {len(system.fields)}")
    print(f"Matrix shape: {system.matrix.rows} x {system.matrix.cols}")
    print(f"Group: {result.group}")
    print(f"Rank: {result.smith.rank}")
    print("Smith diagonal: " + str(list(result.smith.diagonal)))
    print("Generator conservation: verified")
    for i, generator in enumerate(result.generators, 1):
        print(f"  g{i}: {generator.label} (T column {generator.column + 1})")
    if args.command == "charges":
        if not result.generators:
            print("No nontrivial generators.")
        else:
            print("\nCharges (independent fields and conjugates):")
            rows = charge_table(system, result)
            width = max([len("Particle"), *(len(row.name) for row in rows)])
            print(f"  {'Particle':<{width}}  " + "  ".join(f"g{i}" for i in range(1, len(result.generators)+1)))
            for row in rows:
                print(f"  {row.name:<{width}}  " + "  ".join(str(q) for q in row.charges))
            print("\nSymmetry-charged fields (not necessarily stable):")
            charged = [f.name for i, f in enumerate(system.fields) if any(g.charges[i] for g in result.generators)]
            print("  " + (", ".join(charged) if charged else "(none)"))
    if getattr(args, "matrices", False):
        for name, matrix in (("A", system.matrix), ("S", result.smith.S), ("D", result.smith.D), ("T", result.smith.T)):
            print(f"\n{name} ({matrix.rows} x {matrix.cols}):")
            for i in range(matrix.rows):
                print("  " + str(list(matrix.row(i))))
    return 0
