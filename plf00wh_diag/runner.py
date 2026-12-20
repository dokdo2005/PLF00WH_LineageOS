from __future__ import annotations

from dataclasses import dataclass
import subprocess
from typing import Sequence


class UnsafeCommand(ValueError):
    pass


@dataclass(frozen=True)
class CommandResult:
    argv: tuple[str, ...]
    returncode: int
    stdout: str
    stderr: str
    timed_out: bool = False

    def summary(self) -> dict[str, object]:
        return {
            "argv": list(self.argv),
            "returncode": self.returncode,
            "timed_out": self.timed_out,
        }


# Only read-only discovery/version operations belong here. Never add db/wl/rd.
ALLOWLIST: dict[str, set[str]] = {
    "adb": {"devices", "version", "get-state", "shell"},
    "fastboot": {"devices", "--version", "getvar"},
    "rkdeveloptool": {"ld", "rfi", "ppt", "-V", "--version"},
    "powershell": {"Get-PnpDevice", "Get-CimInstance"},
    "system_profiler": {"SPUSBDataType"},
    "ioreg": {"-p"},
    "sw_vers": {"-productName"},
    "uname": {"-m"},
}


def validate_command(argv: Sequence[str]) -> tuple[str, ...]:
    values = tuple(argv)
    if not values or values[0] not in ALLOWLIST:
        raise UnsafeCommand("executable is not in the read-only allowlist")
    executable = values[0]
    if len(values) < 2 or values[1] not in ALLOWLIST[executable]:
        raise UnsafeCommand("command is not in the read-only allowlist")
    if any(token in {";", "&&", "|", ">", ">>", "<", "`"} for token in values):
        raise UnsafeCommand("shell metacharacters are not allowed")
    if executable == "adb" and values[1] == "shell":
        # No arbitrary shell commands: only fixed property queries.
        if tuple(values[2:]) not in {
            ("getprop", "ro.product.model"),
            ("getprop", "ro.build.version.release"),
            ("getprop", "ro.kernel.version"),
            ("getprop", "ro.treble.enabled"),
            ("getprop", "ro.vndk.version"),
            ("getprop", "ro.boot.avb_version"),
        }:
            raise UnsafeCommand("adb shell command is not a fixed read-only query")
    if executable == "system_profiler" and values != ("system_profiler", "SPUSBDataType", "-json"):
        raise UnsafeCommand("only JSON USB system_profiler query is allowed")
    if executable == "ioreg" and values != ("ioreg", "-p", "IOUSB", "-l", "-w", "0"):
        raise UnsafeCommand("only the fixed read-only IOUSB ioreg query is allowed")
    if executable == "sw_vers" and values != ("sw_vers", "-productName", "-productVersion", "-buildVersion"):
        raise UnsafeCommand("only fixed sw_vers metadata query is allowed")
    if executable == "uname" and values != ("uname", "-m"):
        raise UnsafeCommand("only architecture uname query is allowed")
    return values


class CommandRunner:
    def __init__(self, timeout: float = 5.0):
        self.timeout = timeout
        self.history: list[CommandResult] = []

    def run(self, argv: Sequence[str]) -> CommandResult:
        safe_argv = validate_command(argv)
        try:
            completed = subprocess.run(
                safe_argv, capture_output=True, text=True, timeout=self.timeout,
                shell=False, check=False,
            )
            result = CommandResult(safe_argv, completed.returncode, completed.stdout, completed.stderr)
            self.history.append(result)
            return result
        except subprocess.TimeoutExpired as exc:
            result = CommandResult(safe_argv, -1, exc.stdout or "", exc.stderr or "", True)
            self.history.append(result)
            return result
        except OSError as exc:
            result = CommandResult(safe_argv, 127, "", str(exc))
            self.history.append(result)
            return result

