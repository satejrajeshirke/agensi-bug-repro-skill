from __future__ import annotations
import re
from typing import Dict


def parse_traceback(tb: str) -> Dict[str, str]:
    m = re.findall(r'File "([^"]+)", line (\d+), in (\S+)', tb)
    exc = tb.strip().splitlines()[-1] if tb.strip() else "Exception"
    if not m:
        return {"file": "unknown", "line": "0", "func": "unknown", "exception": exc}
    f, line, func = m[-1]
    return {"file": f, "line": line, "func": func, "exception": exc}
