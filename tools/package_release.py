"""Build ZzXsrv release artifacts from a portable runtime directory.

Produces, under the output directory (full edition):
  zzxsrv-<version>-x64-portable.zip  - xcopy-runnable portable archive
  zzxsrv-<version>-x64-setup.exe     - Inno Setup installer (per-user by
                                       default, optional all-users via dialog)

The slim edition (--edition slim) retains the server, xkbcomp and software
GL, omitting standalone clients and optional 75/100 dpi bitmap fonts.
Artifact names gain a "-slim" infix.

Usage:
  python tools/package_release.py --dist-dir dist/x64/Release \
      [--version 21.1.16.1] [--edition full|slim] \
      [--output-dir dist/release] [--inno ISCC.exe] [--zip-only]

The default --version is parsed from src/xorg-server/hw/xwin/XWin.rc
(VER_FILEVERSION_STR), following the upstream VcXsrv scheme
<xserver version>.<packaging revision>, e.g. 1.20.14.0.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALLBACK_INNO = r"D:\SoftWare\Inno Setup 7\ISCC.exe"
EDITIONS = ("full", "slim")
VERSION_RC = ROOT / "src" / "xorg-server" / "hw" / "xwin" / "XWin.rc"
VERSION_RE = re.compile(r"\d+\.\d+\.\d+(\.\d+)?")

SLIM_EXECUTABLES = {"vcxsrv.exe", "xkbcomp.exe"}
SLIM_REQUIRED = SLIM_EXECUTABLES | {
    "libX11.dll", "swrast_dri.dll", "swrastwgl_dri.dll", "dxtn.dll",
    "xkbdata/rules/base", "fonts/misc/fonts.dir",
}


def rc_version(rc_path: Path = VERSION_RC) -> str:
    """Parse VER_FILEVERSION_STR from XWin.rc: the single source of truth.

    The value follows the upstream VcXsrv convention
    <xserver version>.<packaging revision>, e.g. 21.1.16.1.
    """
    if not rc_path.is_file():
        raise ValueError(f"cannot determine default version: {rc_path} not found")
    match = re.search(
        r'^\s*#define\s+VER_FILEVERSION_STR\s+"([^"]+)"',
        rc_path.read_text(encoding="utf-8"),
        re.MULTILINE,
    )
    if match is None:
        raise ValueError(
            f"cannot determine default version: VER_FILEVERSION_STR not found in {rc_path}")
    version = match.group(1)
    if not re.fullmatch(VERSION_RE, version):
        raise ValueError(
            f"cannot determine default version: VER_FILEVERSION_STR {version!r} in "
            f"{rc_path} is not of the form <xserver>.<revision> (3 or 4 numeric parts)")
    return version


def default_version() -> str:
    return rc_version()


def resolve_inno(explicit: str | None) -> Path | None:
    """Locate ISCC.exe: explicit arg, INNO_SETUP_ISCC, PATH, fallback path."""
    if explicit:
        return Path(explicit)
    env = os.environ.get("INNO_SETUP_ISCC")
    if env:
        return Path(env)
    on_path = shutil.which("ISCC.exe")
    if on_path:
        return Path(on_path)
    fallback = Path(FALLBACK_INNO)
    return fallback if fallback.is_file() else None


def stage_slim(dist_dir: Path, destination: Path) -> None:
    """Use one filtered tree for the ZIP and Inno, without touching the full build."""
    def ignore(directory, names):
        parent = Path(directory).relative_to(dist_dir).as_posix().lower()
        skip = set()
        for name in names:
            lower = name.lower()
            if parent == "fonts" and lower in {"75dpi", "100dpi"}:
                skip.add(name)
            elif parent == "." and lower in {"x0.hosts", ".xdefaults"}:
                skip.add(name)
            elif lower.endswith(".exe") and (parent != "." or lower not in SLIM_EXECUTABLES):
                skip.add(name)
        return skip

    shutil.copytree(dist_dir, destination, ignore=ignore)
    shutil.copy2(ROOT / "COPYING", destination / "COPYING")


def make_zip(dist_dir: Path, zip_path: Path) -> int:
    count = 0
    arc_root = zip_path.stem
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(dist_dir.rglob("*")):
            if path.is_file():
                rel = path.relative_to(dist_dir).as_posix()
                zf.write(path, f"{arc_root}/{rel}")
                count += 1
    return count


def artifact_stem(version: str, edition: str) -> str:
    infix = "-slim" if edition == "slim" else ""
    return f"zzxsrv-{version}-x64{infix}"


def build_installer(args, iss: Path, inno: Path, dist_dir: Path) -> Path:
    out_name = f"{artifact_stem(args.version, args.edition)}-setup"
    # ISCC resolves relative Source paths against the .iss location, not the
    # caller's CWD, so dist/output must be absolute. ISCC also misparses
    # forward slashes inside /D values as new options; pass Windows-native
    # separators.
    cmd = [
        str(inno),
        f"/DZxVersion={args.version}",
        f"/DZxDistDir={os.path.normpath(os.path.abspath(dist_dir))}",
        f"/DZxOutDir={os.path.normpath(os.path.abspath(args.output_dir))}",
        f"/DZxLicenseFile={ROOT / 'COPYING'}",
        f"/DZxOutName={out_name}",
        f"/DZxEdition={args.edition}",
    ]
    cmd.append(str(iss))
    subprocess.run(cmd, check=True)
    return Path(args.output_dir) / f"{out_name}.exe"


def main() -> int:
    parser = argparse.ArgumentParser(description="Build ZzXsrv release artifacts")
    parser.add_argument("--dist-dir", required=True, help="portable runtime directory")
    parser.add_argument("--version", default=None,
                        help="artifact version (default: VER_FILEVERSION_STR from "
                             f"{VERSION_RC.relative_to(ROOT)})")
    parser.add_argument("--edition", choices=EDITIONS, default="full")
    parser.add_argument("--output-dir", default=str(ROOT / "dist" / "release"))
    parser.add_argument("--inno", default=None,
                        help="path to ISCC.exe (default: $INNO_SETUP_ISCC, then PATH, "
                             f"then {FALLBACK_INNO})")
    parser.add_argument("--zip-only", action="store_true")
    args = parser.parse_args()

    if args.version is None:
        try:
            args.version = default_version()
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    if not re.fullmatch(VERSION_RE, args.version):
        print(f"error: invalid version {args.version!r}; expected 3 or 4 numeric parts "
              "(<xserver version>.<packaging revision>)", file=sys.stderr)
        return 1

    dist_dir = Path(args.dist_dir)
    if not (dist_dir / "vcxsrv.exe").is_file():
        print(f"error: {dist_dir} is not a portable runtime (vcxsrv.exe missing)", file=sys.stderr)
        return 1

    if args.edition == "slim":
        missing = sorted(rel for rel in SLIM_REQUIRED if not (dist_dir / rel).is_file())
        if missing:
            print(f"error: missing slim runtime files: {', '.join(missing)}", file=sys.stderr)
            return 1
        with tempfile.TemporaryDirectory(prefix="zzxsrv-") as tmp:
            slim_dir = Path(tmp) / "slim"
            stage_slim(dist_dir, slim_dir)
            return package(args, slim_dir)
    return package(args, dist_dir)


def package(args, dist_dir: Path) -> int:
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    zip_path = out_dir / f"{artifact_stem(args.version, args.edition)}-portable.zip"
    count = make_zip(dist_dir, zip_path)
    print(f"portable zip: {zip_path} ({count} files, {zip_path.stat().st_size} bytes)")

    if not args.zip_only:
        inno = resolve_inno(args.inno)
        if inno is None or not inno.is_file():
            print("error: Inno Setup compiler (ISCC.exe) not found; pass --inno, set "
                  "INNO_SETUP_ISCC, or add it to PATH", file=sys.stderr)
            return 1
        setup = build_installer(args, ROOT / "installer" / "zzxsrv-64.iss", inno, dist_dir)
        print(f"installer: {setup} ({setup.stat().st_size} bytes)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
