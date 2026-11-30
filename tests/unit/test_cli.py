import pytest

from ufosym import __version__
from ufosym.cli import main


def test_version(capsys):

    with pytest.raises(SystemExit) as exc:
        main(["--version"])

    assert exc.value.code == 0

    output = capsys.readouterr().out.strip()

    assert output == f"ufosym {__version__}"


def test_help(capsys):

    with pytest.raises(SystemExit) as exc:
        main(["--help"])

    assert exc.value.code == 0

    output = capsys.readouterr().out

    assert "usage: ufosym" in output
