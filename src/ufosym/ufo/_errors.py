"""Diagnostic messages for import failures; never rewrite UFO code."""
from pathlib import Path
import re


def format_import_error(stderr: str, model_path: Path) -> str:
    trace = stderr.strip()
    # Restrict the diagnosis to recognized legacy idioms.
    reason = None
    method = re.search(r"^AttributeError: 'dict' object has no attribute '(iteritems|iterkeys|itervalues)'", trace, re.M)
    if method:
        reason = f"dict.{method.group(1)}() is not supported in Python 3."
    elif re.search(r"^NameError: name 'xrange' is not defined", trace, re.M):
        reason = "xrange() is not supported in Python 3."
    elif re.search(r"^SyntaxError: Missing parentheses in call to 'print'", trace, re.M):
        reason = "Python 2 print statement is not supported in Python 3."
    frames = re.findall(r'^\s*File "([^"\n]+)", line (\d+)', trace, re.M)
    location = None
    for filename, line in reversed(frames):
        try:
            relative = Path(filename).resolve().relative_to(model_path.resolve())
        except ValueError:
            continue
        location = (relative, line)
        break
    if reason and location:
        return ("Incompatible UFO model.\n\n"
                "The model appears to contain legacy Python 2 code.\n\n"
                f"File: {location[0]}\nLine: {location[1]}\nReason: {reason}\n\n"
                "UFOSym requires Python 3-compatible UFO models.")
    return f"UFO import failed:\n{trace or '(no diagnostic output)'}"
