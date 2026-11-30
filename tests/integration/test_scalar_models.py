from pathlib import Path

import pytest
from ufosym.ufo import load_ufo
from ufosym.symmetry import build_constraints, reconstruct_symmetry, charge_table
from ufosym.cli import main


@pytest.mark.parametrize('order', [3, 4])
def test_scalar_portal(order, capsys):
    path = Path(__file__).resolve().parents[1] / 'fixtures' / f'ScalarZ{order}'
    model = load_ufo(path, trusted=True)
    system = build_constraints(model)
    assert system.matrix.tolist() == [[order]]
    result = reconstruct_symmetry(system.matrix)
    assert result.group == f'Z_{order}'
    charges = {r.name: r.charges[0] for r in charge_table(system, result)}
    assert charges['X'] in (1, order - 1)
    assert (charges['X'] + charges['X~']) % order == 0
    assert main(['charges', str(path), '--trust-ufo']) == 0
    assert f'Group: Z_{order}' in capsys.readouterr().out
