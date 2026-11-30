from types import SimpleNamespace as NS
from .particles import X, Xbar, h


def vertex(name, particles, coupling):
    return NS(name=name, particles=particles, couplings={(0, 0): NS(name=coupling)})


# Field content of |X|^4, |X|^2 H^dagger H, and X^4 + h.c.
# Higgs portal written after electroweak symmetry breaking.
all_vertices = [
    vertex('V_1', [X, Xbar, X, Xbar], 'GC_self'),
    vertex('V_2', [X, Xbar, h], 'GC_portal3'),
    vertex('V_3', [X, Xbar, h, h], 'GC_portal4'),
    vertex('V_4', [X] * 4, 'GC_break'),
    vertex('V_5', [Xbar] * 4, 'GC_break_conj'),
]
