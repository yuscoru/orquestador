"""USER-manual ISS035 cleanup; default/check mode never removes files.

Only the frozen 10 downloaded ZIPs and 20 old AHP traces are eligible. No target
body is read, hashed, copied, archived or truncated. No service is signalled.
The current AHP group, installed extensions, repos and histories are excluded.
Use --apply only from the user's terminal, not an agent tool: these shared-root
paths are outside agent write ownership. Metadata/FD checks reduce races but
cannot freeze other processes or make a multi-file unlink transaction atomic.
On any failure stop, report partial progress, and do not retry/expand the scope.
"""

import contextlib
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import time

MANIFEST = Path(__file__).with_name("iss035-vscode-targets.json")
MANIFEST_SHA256 = "675884e3f66292ada3077c08ff1d2d967618887f86827436bd9bd24c0250ece6"
ROOTS = {
    "cache": Path("/root/.vscode-server/extensionsCache"),
    "signatures": Path("/root/.vscode-server/extensionsCache/.trash"),
    "logs": Path("/root/.vscode-server/data/logs/20261103T091000/ahp"),
}
SERVICES = (
    (2202927, 83244112, "/root/soarplus-frontend-app1", "/root/.local/share/pi-node/node-v22.23.3-linux-x64/bin/node", None),
    (2202941, 83244149, "/root/soarplus-frontend-app1", "/root/.local/share/pi-node/node-v22.23.3-linux-x64/bin/node", "127.0.0.1:3000"),
    (16661, 13344945, "/root/soarplus-api/api", "/usr/local/bin/python3.12", "127.0.0.1:8000"),
    (2133570, 82782078, "/root/soarplus-agentics", "/usr/local/bin/python3.12", "0.0.0.0:8080"),
)


def file_identity(info):
    """Fingerprint identity/change metadata, never file content or secret bytes."""
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns,
            info.st_ctime_ns, info.st_mode, info.st_uid, info.st_gid, info.st_nlink]


def directory_identity(info):
    """Pin directory identity/ownership, not live directory mtime or contents."""
    return [info.st_dev, info.st_ino, info.st_mode, info.st_uid, info.st_gid]


def trace_group(name):
    """Group rotation basenames without reading private JSONL traffic."""
    return re.sub(r"(?:\.\d+)?\.jsonl$", "", name)


def load_plan():
    """Load only the bundled, digest-pinned public metadata; no alternate plan."""
    fd = os.open(MANIFEST, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as stream:
        raw = stream.read()
    if hashlib.sha256(raw).hexdigest() != MANIFEST_SHA256:
        raise RuntimeError("Frozen metadata plan changed; refusing cleanup")
    plan = json.loads(raw)
    rows = plan["files"]
    if (len(rows) != 30 or len({(r[0], r[1]) for r in rows}) != 30
            or sum(r[0] == "logs" for r in rows) != 20):
        raise RuntimeError("Expected exactly 10 cached ZIPs and 20 old traces")
    for key, name, expected in rows:
        if key not in ROOTS or Path(name).name != name or name in ("", ".", ".."):
            raise RuntimeError("Invalid fixed target basename")
        if len(expected) != 9 or not stat.S_ISREG(expected[5]) or expected[8] != 1:
            raise RuntimeError("Expected a frozen, unshared regular file")
        if key == "logs":
            host = re.search(r"-agent-host-(\d+)-", name)
            if not host or not 1 <= int(host.group(1)) <= 11:
                raise RuntimeError("Current or unknown trace group is excluded")
    return plan


def open_directories(stack, plan):
    """Hold no-follow directory FDs; canonical roots cannot be redirected."""
    handles = {}
    for key, path in ROOTS.items():
        if path.resolve(strict=True) != path:
            raise RuntimeError("Canonical target directory is now a symlink")
        fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        stack.callback(os.close, fd)
        if directory_identity(os.fstat(fd)) != plan["directories"][key]:
            raise RuntimeError("Target directory identity/ownership changed")
        handles[key] = fd
    return handles


def verify_inventory(handles, remaining, approved):
    """Refuse new cache activity or changed old groups; ignore live groups 12+."""
    for key in ("cache", "signatures"):
        expected = {name for kind, name, _ in remaining if kind == key}
        if key == "cache":
            expected.add(".trash")
        if set(os.listdir(handles[key])) != expected:
            raise RuntimeError("Download cache inventory changed; stop")
    groups = {trace_group(name) for key, name, _ in approved if key == "logs"}
    expected = {name for key, name, _ in remaining if key == "logs"}
    found = {name for name in os.listdir(handles["logs"])
             if name.endswith(".jsonl") and trace_group(name) in groups}
    if found != expected:
        raise RuntimeError("Old trace group inventory changed; stop")


def verify_files(handles, rows):
    """Require exact frozen metadata and one-hour age; never open target bodies."""
    allocated = 0
    for key, name, expected in rows:
        info = os.stat(name, dir_fd=handles[key], follow_symlinks=False)
        if file_identity(info) != expected:
            raise RuntimeError("Target changed/replaced: " + name)
        if time.time_ns() - info.st_mtime_ns < 3600 * 10**9:
            raise RuntimeError("Target has recent activity: " + name)
        allocated += info.st_blocks * 512
    return allocated


def verify_services():
    """Check only proc/listener metadata; no HTTP, argv, environment or signals."""
    listeners = subprocess.check_output(
        ["/usr/bin/ss", "-ltnpH"], text=True,
        env={"PATH": "/usr/bin:/bin", "LANG": "C"},
    ).splitlines()
    for pid, start, cwd, exe, endpoint in SERVICES:
        process = Path("/proc") / str(pid)
        fields = (process / "stat").read_text().rsplit(")", 1)[1].split()
        if (int(fields[19]) != start or str((process / "cwd").resolve()) != cwd
                or str((process / "exe").resolve()) != exe):
            raise RuntimeError("Service identity changed: " + str(pid))
        if pid == 2202941 and int(fields[1]) != 2202927:
            raise RuntimeError("Frontend listener ancestry changed")
        if endpoint and not any(endpoint in line.split() and f"pid={pid}," in line
                                for line in listeners):
            raise RuntimeError("Expected listener missing: " + endpoint)


def verify_unused(rows):
    """Reject live FD/mapped inode references; inspect metadata, not process data.

    Normal process-exit races are skipped; unreadable live process metadata is a
    blocker. Open/append/close writers can escape any instant scan, so this is
    combined with frozen identity/age and a bounded stability observation.
    """
    identities = {(expected[0], expected[1]) for _, _, expected in rows}
    for process in Path("/proc").iterdir():
        if not process.name.isdigit():
            continue
        try:
            for fd in (process / "fd").iterdir():
                try:
                    info = fd.stat()
                except (FileNotFoundError, ProcessLookupError):
                    continue
                if (info.st_dev, info.st_ino) in identities:
                    raise RuntimeError("Target has an open FD; stop")
            for line in (process / "maps").read_text().splitlines():
                fields = line.split(maxsplit=5)
                major, minor = (int(value, 16) for value in fields[3].split(":"))
                if (os.makedev(major, minor), int(fields[4])) in identities:
                    raise RuntimeError("Target has mapped segments; stop")
        except (FileNotFoundError, ProcessLookupError):
            continue


def run(apply=False):
    """Validate exact allowlist; unlink only on explicit USER --apply.

    No retry, archive, broad discovery/deletion, directory removal or fallback.
    Per-file checks and directory-relative unlink limit races, not atomicity.
    Partial failures report deletion count and must be reviewed, never forced.
    """
    deleted = 0
    try:
        if os.geteuid() != 0:
            raise RuntimeError("Run from the root user's terminal")
        plan = load_plan()
        approved = plan["files"]
        remaining = list(approved)
        before = os.statvfs("/root")
        with contextlib.ExitStack() as stack:
            handles = open_directories(stack, plan)
            verify_inventory(handles, remaining, approved)
            allocated = verify_files(handles, remaining)
            verify_services()
            verify_unused(remaining)
            print("Validando estabilidad durante 15 segundos; sin leer cuerpos...", flush=True)
            time.sleep(15)
            verify_inventory(handles, remaining, approved)
            verify_files(handles, remaining)
            verify_services()
            verify_unused(remaining)
            print(json.dumps({"mode": "APPLY" if apply else "CHECK_ONLY",
                              "approved_files": len(approved),
                              "estimated_reclaim_MiB": round(allocated / 2**20, 1)}), flush=True)
            if apply:
                for key, name, expected in approved:
                    verify_inventory(handles, remaining, approved)
                    verify_files(handles, remaining)
                    verify_services()
                    verify_unused(remaining)
                    # No target FD/body read. Check again immediately before unlinkat.
                    verify_files(handles, [(key, name, expected)])
                    os.unlink(name, dir_fd=handles[key])
                    deleted += 1
                    remaining.pop(0)
                    print(json.dumps({"deleted": deleted, "category": key, "name": name}), flush=True)
                verify_inventory(handles, remaining, approved)
                verify_services()
        after = os.statvfs("/root")
        print(json.dumps({"status": "DELETED" if apply else "CHECK_PASSED_NO_DELETION",
                          "deleted_files": deleted,
                          "root_available_before_bytes": before.f_bavail * before.f_frsize,
                          "root_available_after_bytes": after.f_bavail * after.f_frsize,
                          "archived_or_copied": False}), flush=True)
        return 0
    except (Exception, KeyboardInterrupt) as error:
        print(json.dumps({"status": "STOP_NO_RETRY", "deleted_files": deleted,
                          "error_type": type(error).__name__, "detail": str(error)}), flush=True)
        return 1


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"], ["--apply"]):
        sys.exit("Only --check (default) or USER-manual --apply is allowed")
    sys.exit(run(apply=sys.argv[1:] == ["--apply"]))
