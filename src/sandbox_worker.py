"""Persistent Python REPL driven by JSON lines on stdin; one namespace per episode."""
import contextlib
import io
import json
import sys
import traceback
import warnings

import matplotlib

matplotlib.use("Agg")
warnings.filterwarnings("ignore")

def _no_input(*_):
    raise RuntimeError("input() is not available in this environment")


namespace = {"__name__": "__main__", "input": _no_input}
out_stream = sys.stdout

for line in sys.stdin:
    req = json.loads(line)
    buf = io.StringIO()
    error = False
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            exec(compile(req["code"], "<agent>", "exec"), namespace)
        except BaseException:
            error = True
            tb = traceback.format_exc().splitlines()
            buf.write("\n".join(tb[-6:]))
    out_stream.write(json.dumps({"output": buf.getvalue(), "error": error}) + "\n")
    out_stream.flush()
