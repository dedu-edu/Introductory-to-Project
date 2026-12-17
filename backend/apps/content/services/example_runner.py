"""Жишээ кодыг тусгаарласан процесст ажиллуулах (FR-07, MOD-02).

Код бүрийг "python -I -X utf8"-оор түр хавтаст, тусдаа процесст ажиллуулна.
Хугацаа хэтэрвэл процессыг зогсоож error="TIMEOUT" буцаана.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from django.conf import settings

TRACE_RE = re.compile(r'File ".*example\.py", line (\d+)')


@dataclass(frozen=True)
class RunResult:
    ok: bool
    stdout: str
    error: str
    seconds: float
    line: int | None = None  # код доторх алдаатай мөр

    def output_matches(self, expected: str) -> bool:
        return self.stdout.rstrip("\n") == expected.rstrip("\n")


def run_code(code: str, timeout: float | None = None) -> RunResult:
    timeout = timeout if timeout is not None else settings.EXAMPLE_TIMEOUT_SECONDS
    with tempfile.TemporaryDirectory(prefix="pydocs-example-") as tmp:
        script = Path(tmp) / "example.py"
        script.write_text(code, encoding="utf-8")
        started = time.perf_counter()
        try:
            completed = subprocess.run(
                [sys.executable, "-I", "-X", "utf8", str(script)],
                cwd=tmp,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=timeout,
                stdin=subprocess.DEVNULL,
            )
        except subprocess.TimeoutExpired:
            return RunResult(False, "", "TIMEOUT", time.perf_counter() - started)
        seconds = time.perf_counter() - started
    if completed.returncode != 0:
        lines = completed.stderr.strip().splitlines()
        found = TRACE_RE.findall(completed.stderr)
        error = lines[-1] if lines else f"exit {completed.returncode}"
        return RunResult(False, completed.stdout, error, seconds, int(found[-1]) if found else None)
    return RunResult(True, completed.stdout, "", seconds)
