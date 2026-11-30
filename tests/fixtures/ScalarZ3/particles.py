from types import SimpleNamespace as NS


def scalar(name, antiname, pdg, mass):
    return NS(name=name, antiname=antiname, pdg_code=pdg, spin=1,
              color=1, charge=0, mass=NS(name=mass), width=NS(name='ZERO'))


X = scalar('X', 'X~', 9000001, 'MX')
Xbar = scalar('X~', 'X', -9000001, 'MX')
h = scalar('h', 'h', 25, 'MH')
all_particles = [X, Xbar, h]
