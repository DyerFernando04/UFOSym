import pytest
from ufosym.ufo import load_ufo, UFOError
from ufosym.cli import main


@pytest.mark.parametrize('source,reason', [
    ('{}.iteritems()\n', 'dict.iteritems()'),
    ('xrange(3)\n', 'xrange()'),
    ('print "legacy"\n', 'Python 2 print statement'),
])
def test_legacy_diagnostic(tmp_path, capsys, source, reason):
    (tmp_path / '__init__.py').write_text('from . import particles\n')
    (tmp_path / 'particles.py').write_text(source)
    (tmp_path / 'vertices.py').touch()
    with pytest.raises(SystemExit) as exc:
        main(['symmetry', str(tmp_path), '--trust-ufo'])
    assert exc.value.code == 1
    err = capsys.readouterr().err
    for text in ('Incompatible UFO model', 'legacy Python 2', 'File: particles.py', 'Line: 1', reason, 'Python 3-compatible'):
        assert text in err
    assert 'Traceback' not in err
    assert (tmp_path / 'particles.py').read_text() == source


def test_other_import_error(tmp_path):
    (tmp_path / '__init__.py').write_text('raise RuntimeError("ordinary failure")\n')
    (tmp_path / 'particles.py').touch()
    (tmp_path / 'vertices.py').touch()
    with pytest.raises(UFOError, match='ordinary failure') as exc:
        load_ufo(tmp_path, trusted=True)
    assert 'Traceback' in str(exc.value)
    assert 'legacy Python 2' not in str(exc.value)
