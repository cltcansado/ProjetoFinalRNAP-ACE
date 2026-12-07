import json
import os
import queue
import subprocess
import sys
import threading

WORKER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sandbox_worker.py")


class Sandbox:
    """Stateful code executor in a separate process, killed and restarted on timeout."""

    def __init__(self, workdir, timeout=60, max_output=2000):
        self.workdir = workdir
        self.timeout = timeout
        self.max_output = max_output
        os.makedirs(workdir, exist_ok=True)
        self.proc = None
        self._start()

    def _start(self):
        env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg")
        self.proc = subprocess.Popen(
            [sys.executable, "-u", WORKER],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            cwd=self.workdir, env=env, text=True, encoding="utf-8",
        )
        self.q = queue.Queue()
        threading.Thread(target=self._reader, args=(self.proc, self.q), daemon=True).start()

    @staticmethod
    def _reader(proc, q):
        for line in proc.stdout:
            q.put(line)
        q.put(None)  # EOF: worker died

    def _reset(self, message):
        self.close()
        self._start()
        return f"{message} (interpreter state was reset)", True

    def run(self, code):
        if self.proc.poll() is not None:
            self._start()
        try:
            self.proc.stdin.write(json.dumps({"code": code}) + "\n")
            self.proc.stdin.flush()
        except OSError:
            return self._reset("RuntimeError: the Python interpreter crashed")
        try:
            line = self.q.get(timeout=self.timeout)
        except queue.Empty:
            return self._reset(f"TimeoutError: execution exceeded {self.timeout}s")
        if line is None:
            return self._reset("RuntimeError: the Python interpreter crashed while running this code")
        res = json.loads(line)
        out = res["output"].strip() or "(no output; use print() to see values)"
        if len(out) > self.max_output:
            out = out[: self.max_output] + f"\n...[truncated {len(out) - self.max_output} chars]"
        return out, res["error"]

    def close(self):
        if self.proc and self.proc.poll() is None:
            self.proc.kill()
            self.proc.wait()
