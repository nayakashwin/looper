"""Drive looper.py through a real pty and report what the screen showed.

Usage: python drive.py [--looper-args ...] -- <keys as a string, e.g. "' 's q">
Used by the live checks; keeps the pty plumbing in one tested place instead of
in throwaway heredocs.
"""
import os
import pty
import re
import select
import sys
import time

ANSI = re.compile(rb"\x1b\[[0-9;]*[A-Za-z]")


class Session:
    def __init__(self, *looper_args, settle=3.0):
        here = os.path.dirname(os.path.abspath(__file__))
        py = os.path.join(here, ".venv", "bin", "python")
        script = os.path.join(here, "looper.py")
        self.pid, self.fd = pty.fork()
        if self.pid == 0:
            os.environ["TERM"] = "xterm"
            os.execv(py, [py, script, *looper_args])
        self.buf = b""
        self.pump(time.time() + settle)

    def pump(self, until=None):
        """Drain the pty until `until` (a time.time() value)."""
        until = until if until is not None else time.time() + 0.2
        while time.time() < until:
            if select.select([self.fd], [], [], 0.05)[0]:
                try:
                    d = os.read(self.fd, 65536)
                except OSError:
                    break
                if not d:
                    break
                self.buf += d
        return self.buf

    def keys(self, *seq, gap=0.35, settle=0.6):
        for k in seq:
            os.write(self.fd, k.encode() if isinstance(k, str) else k)
            self.pump(time.time() + gap)
        self.pump(time.time() + settle)

    def screen(self):
        return ANSI.sub(b"", self.buf).decode(errors="replace")

    def last_frame(self):
        frames = [f for f in self.buf.split(b"\x1b[2J") if f.strip()]
        return ANSI.sub(b"", frames[-1]).decode(errors="replace") if frames else ""

    def alive(self):
        try:
            return os.waitpid(self.pid, os.WNOHANG)[0] == 0
        except ChildProcessError:
            return False

    def quit(self):
        try:
            os.write(self.fd, b"q")
        except OSError:
            pass
        self.pump(time.time() + 0.6)
        try:
            _, st = os.waitpid(self.pid, 0)
            return os.waitstatus_to_exitcode(st)
        except ChildProcessError:
            return None

    def kill(self):
        try:
            os.kill(self.pid, 9)
            os.waitpid(self.pid, 0)
        except (ProcessLookupError, ChildProcessError):
            pass


def check(name, cond, extra=""):
    print(f"  {'PASS' if cond else 'FAIL'}  {name}{(' — ' + extra) if extra else ''}")
    return bool(cond)
