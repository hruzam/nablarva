"""ABI-6 IPC scopes, applied only in the child that execs the sandbox subject.

UAPI: linux/landlock.h; kernel v6.18 userspace-api/landlock.html, IPC scoping.
No filesystem or TCP access rights are handled by this ruleset. Fail closed.
"""
import ctypes
import errno
import json
import os
from pathlib import Path
import platform
import socket
import sys

CREATE_RULESET = 444
RESTRICT_SELF = 446
CREATE_RULESET_VERSION = 1
SCOPE_ABSTRACT_UNIX_SOCKET = 1 << 0
SCOPE_SIGNAL = 1 << 1
PR_SET_NO_NEW_PRIVS = 38


class Ruleset(ctypes.Structure):
    # The 24-byte ABI-6 prefix is valid on later ABIs too.
    _fields_ = [("handled_access_fs", ctypes.c_uint64),
                ("handled_access_net", ctypes.c_uint64), ("scoped", ctypes.c_uint64)]


def _libc():
    if platform.machine() not in ("x86_64", "aarch64"):
        raise RuntimeError("unsupported architecture for the verified Landlock syscall numbers")
    library = ctypes.CDLL(None, use_errno=True)
    library.syscall.restype = ctypes.c_long
    library.prctl.restype = ctypes.c_int
    return library


def _checked(result):
    if result < 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))
    return result


def abi_version() -> int:
    return _checked(_libc().syscall(ctypes.c_long(CREATE_RULESET), ctypes.c_void_p(),
                                  ctypes.c_size_t(0), ctypes.c_uint(CREATE_RULESET_VERSION)))


def enforce_scopes() -> dict:
    abi = abi_version()
    if abi < 6:
        raise RuntimeError(f"Landlock ABI {abi} lacks the required IPC scopes (need 6)")
    library = _libc()
    attributes = Ruleset(0, 0, SCOPE_ABSTRACT_UNIX_SOCKET | SCOPE_SIGNAL)
    descriptor = _checked(library.syscall(ctypes.c_long(CREATE_RULESET), ctypes.byref(attributes),
                                         ctypes.c_size_t(ctypes.sizeof(attributes)), ctypes.c_uint(0)))
    try:
        _checked(library.prctl(ctypes.c_int(PR_SET_NO_NEW_PRIVS), ctypes.c_ulong(1),
                              ctypes.c_ulong(0), ctypes.c_ulong(0), ctypes.c_ulong(0)))
        _checked(library.syscall(ctypes.c_long(RESTRICT_SELF), ctypes.c_int(descriptor), ctypes.c_uint(0)))
    finally:
        os.close(descriptor)
    return {"abi": abi, "applied": True, "scoped": attributes.scoped,
            "abstract_unix_socket": True, "signal": True}


def probe_canary(name: str) -> dict:
    if not name.startswith("relaytest-"):
        raise ValueError("only a run-owned canary may be probed")
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
        client.settimeout(1)
        try:
            client.connect("\0" + name)
            return {"address": "@" + name, "reachable": True, "errno": None}
        except OSError as error:
            return {"address": "@" + name, "reachable": False,
                    "errno": errno.errorcode.get(error.errno, str(error.errno))}


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) == 2 and args[0] == "canary":
        print(json.dumps(probe_canary(args[1]), sort_keys=True))
        return 0
    if len(args) < 4 or args[0] != "exec" or args[2] != "--":
        raise ValueError("expected exec <evidence.json> -- <program> [arguments]")
    evidence = enforce_scopes()
    path = Path(args[1])
    with path.open("w") as output:
        json.dump(evidence, output, sort_keys=True)
        output.write("\n")
    path.chmod(0o600)
    os.execvpe(args[3], args[3:], os.environ)


if __name__ == "__main__":
    raise SystemExit(main())
