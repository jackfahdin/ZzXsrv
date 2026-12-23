"""Release packaging must produce a portable zip that faithfully mirrors the dist tree."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import zipfile


HELPER = Path(__file__).resolve().parents[1] / "package_release.py"


class ReleasePackageTests(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location("package_release", HELPER)
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)
        self.temporary = tempfile.TemporaryDirectory(prefix="zzxsrv release ")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.dist = self.root / "dist"
        (self.dist / "fonts" / "misc").mkdir(parents=True)
        (self.dist / "vcxsrv.exe").write_bytes(b"server")
        (self.dist / "libX11.dll").write_bytes(b"lib")
        (self.dist / "fonts" / "misc" / "fonts.dir").write_text("1\n")
        self.out = self.root / "out"
        self.out.mkdir()

    def populate_runtime(self):
        for rel in (
            "xkbcomp.exe", "swrast_dri.dll", "swrastwgl_dri.dll", "dxtn.dll",
            "libxml2.dll", "libiconv.dll", "xkbdata/rules/base", "fonts/TTF/example.ttf",
            "licenses/xkbcomp/COPYING", "fonts/75dpi/a.pcf", "fonts/100dpi/b.pcf",
            "X0.hosts", ".Xdefaults", "xlaunch.exe", "xauth.exe", "tools/Extra.EXE",
        ):
            path = self.dist / rel
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(rel.encode())

    def run_release(self, edition, *options):
        argv = ["package_release.py", "--dist-dir", str(self.dist), "--version", "1.0.0",
                "--edition", edition, "--output-dir", str(self.out), *options]
        with mock.patch("sys.argv", argv):
            return self.module.main()

    def zip_names(self, zip_path):
        with zipfile.ZipFile(zip_path) as zf:
            self.assertIsNone(zf.testzip())
            return zf.namelist()

    def test_zip_mirrors_dist_tree(self):
        zip_path = self.out / "zzxsrv-1.0.0-x64-portable.zip"
        count = self.module.make_zip(self.dist, zip_path)
        self.assertEqual(count, 3)
        self.assertEqual(
            sorted(self.zip_names(zip_path)),
            [
                "zzxsrv-1.0.0-x64-portable/fonts/misc/fonts.dir",
                "zzxsrv-1.0.0-x64-portable/libX11.dll",
                "zzxsrv-1.0.0-x64-portable/vcxsrv.exe",
            ],
        )

    def test_missing_dist_is_rejected(self):
        argv = ["package_release.py", "--dist-dir", str(self.root / "nope"), "--zip-only"]
        with unittest.mock.patch("sys.argv", argv):
            self.assertEqual(self.module.main(), 1)

    def test_slim_keeps_rendering_keyboard_and_licenses_without_changing_full(self):
        self.populate_runtime()
        self.assertEqual(self.run_release("slim", "--zip-only"), 0)
        slim = self.out / "zzxsrv-1.0.0-x64-slim-portable.zip"
        expected = {
            "vcxsrv.exe", "xkbcomp.exe", "libX11.dll", "swrast_dri.dll",
            "swrastwgl_dri.dll", "dxtn.dll", "libxml2.dll", "libiconv.dll",
            "xkbdata/rules/base", "fonts/misc/fonts.dir", "fonts/TTF/example.ttf",
            "licenses/xkbcomp/COPYING", "COPYING",
        }
        self.assertEqual(set(self.zip_names(slim)), {f"{slim.stem}/{n}" for n in expected})

        self.assertEqual(self.run_release("full", "--zip-only"), 0)
        full = self.out / "zzxsrv-1.0.0-x64-portable.zip"
        expected.remove("COPYING")
        expected.update({"fonts/75dpi/a.pcf", "fonts/100dpi/b.pcf", "X0.hosts",
                         ".Xdefaults", "xlaunch.exe", "xauth.exe", "tools/Extra.EXE"})
        self.assertEqual(set(self.zip_names(full)), {f"{full.stem}/{n}" for n in expected})

    def test_slim_rejects_missing_runtime_before_writing_zip(self):
        self.populate_runtime()
        for name in ("xkbcomp.exe", "swrast_dri.dll", "xkbdata/rules/base", "fonts/misc/fonts.dir"):
            with self.subTest(name=name):
                path = self.dist / name
                path.unlink()
                self.assertEqual(self.run_release("slim", "--zip-only"), 1)
                self.assertFalse(list(self.out.iterdir()))
                path.touch()

    def test_slim_installer_receives_the_same_files_as_zip(self):
        self.populate_runtime()
        inno = self.root / "ISCC.exe"
        inno.touch()
        zip_path = self.out / "zzxsrv-1.0.0-x64-slim-portable.zip"

        def compile_installer(cmd, check):
            self.assertIn("/DZxEdition=slim", cmd)
            self.assertIn("/DZxOutName=zzxsrv-1.0.0-x64-slim-setup", cmd)
            source = Path(next(arg.split("=", 1)[1] for arg in cmd if arg.startswith("/DZxDistDir=")))
            with zipfile.ZipFile(zip_path) as archive:
                self.assertEqual(
                    {name: archive.read(name) for name in archive.namelist()},
                    {f"{zip_path.stem}/{p.relative_to(source).as_posix()}": p.read_bytes()
                     for p in source.rglob("*") if p.is_file()},
                )
            (self.out / "zzxsrv-1.0.0-x64-slim-setup.exe").touch()

        with mock.patch.object(self.module.subprocess, "run", side_effect=compile_installer) as run:
            self.assertEqual(self.run_release("slim", "--inno", str(inno)), 0)
            run.assert_called_once()

    def test_artifact_stem(self):
        self.assertEqual(self.module.artifact_stem("1.0.0", "full"), "zzxsrv-1.0.0-x64")
        self.assertEqual(self.module.artifact_stem("1.0.0", "slim"), "zzxsrv-1.0.0-x64-slim")

    def write_rc(self, version=None):
        rc = self.root / "XWin.rc"
        if version is None:
            rc.write_text("#define VER_PRODUCTVERSION_STR      \"1.0.0.0\"\n")
        else:
            rc.write_text(f'#define VER_FILEVERSION_STR         "{version}"\n')
        return rc

    def test_rc_version_parses_four_part_version(self):
        rc = self.write_rc("21.1.16.1")
        self.assertEqual(self.module.rc_version(rc), "21.1.16.1")

    def test_rc_version_rejects_malformed_value(self):
        with self.assertRaisesRegex(ValueError, "VER_FILEVERSION_STR"):
            self.module.rc_version(self.write_rc("not-a-version"))
        with self.assertRaisesRegex(ValueError, "VER_FILEVERSION_STR"):
            self.module.rc_version(self.write_rc("21.1"))
        with self.assertRaisesRegex(ValueError, "VER_FILEVERSION_STR"):
            self.module.rc_version(self.write_rc("21.1.16.1.2"))

    def test_rc_version_missing_file_or_define(self):
        with self.assertRaisesRegex(ValueError, "not found"):
            self.module.rc_version(self.root / "absent.rc")
        rc = self.write_rc()  # no VER_FILEVERSION_STR at all
        with self.assertRaisesRegex(ValueError, "VER_FILEVERSION_STR"):
            self.module.rc_version(rc)

    def expected_repo_version(self):
        # Independent regex against the real XWin.rc so version bumps do not
        # require touching these tests.
        import re
        text = self.module.VERSION_RC.read_text(encoding="utf-8")
        return re.search(r'VER_FILEVERSION_STR\s+"([^"]+)"', text).group(1)

    def test_rc_version_matches_repo_source_of_truth(self):
        expected = self.expected_repo_version()
        self.assertEqual(self.module.rc_version(self.module.VERSION_RC), expected)
        self.assertEqual(self.module.default_version(), expected)

    def test_cli_defaults_to_rc_version(self):
        argv = ["package_release.py", "--dist-dir", str(self.dist),
                "--output-dir", str(self.out), "--zip-only"]
        with unittest.mock.patch("sys.argv", argv):
            self.assertEqual(self.module.main(), 0)
        expected = self.expected_repo_version()
        self.assertTrue((self.out / f"zzxsrv-{expected}-x64-portable.zip").is_file())

    def test_cli_explicit_version_overrides_rc_default(self):
        argv = ["package_release.py", "--dist-dir", str(self.dist), "--version", "1.20.14.0",
                "--output-dir", str(self.out), "--zip-only"]
        with unittest.mock.patch("sys.argv", argv):
            self.assertEqual(self.module.main(), 0)
        self.assertTrue((self.out / "zzxsrv-1.20.14.0-x64-portable.zip").is_file())

    def test_cli_rejects_invalid_version(self):
        for bad in ("2026.9", "1.2.3.4.5", "21.1.16.1-beta", "v21.1.16.1"):
            argv = ["package_release.py", "--dist-dir", str(self.dist), "--version", bad,
                    "--output-dir", str(self.out), "--zip-only"]
            with unittest.mock.patch("sys.argv", argv):
                self.assertEqual(self.module.main(), 1, bad)
        # Three-part versions remain accepted under the relaxed format check.
        argv = ["package_release.py", "--dist-dir", str(self.dist), "--version", "21.1.16",
                "--output-dir", str(self.out), "--zip-only"]
        with unittest.mock.patch("sys.argv", argv):
            self.assertEqual(self.module.main(), 0)
        self.assertTrue((self.out / "zzxsrv-21.1.16-x64-portable.zip").is_file())

    def test_resolve_inno_precedence(self):
        explicit = self.root / "explicit" / "ISCC.exe"
        self.assertEqual(self.module.resolve_inno(str(explicit)), explicit)
        with mock.patch.dict("os.environ", {"INNO_SETUP_ISCC": r"C:\env\ISCC.exe"}):
            self.assertEqual(self.module.resolve_inno(None), Path(r"C:\env\ISCC.exe"))
        with mock.patch.dict("os.environ", {}, clear=True), \
                mock.patch.object(self.module.shutil, "which", return_value=r"C:\path\ISCC.exe"):
            self.assertEqual(self.module.resolve_inno(None), Path(r"C:\path\ISCC.exe"))
        with mock.patch.dict("os.environ", {}, clear=True), \
                mock.patch.object(self.module.shutil, "which", return_value=None), \
                mock.patch.object(self.module, "FALLBACK_INNO", str(self.root / "missing" / "ISCC.exe")):
            self.assertIsNone(self.module.resolve_inno(None))

    def test_installer_command_absolutizes_relative_dirs(self):
        # ISCC resolves relative Source paths against the .iss location, so a
        # relative --dist-dir (as used by CI) must reach ISCC as absolute.
        import os
        args = mock.Mock(version="21.1.16.1", edition="full",
                         dist_dir=os.path.join("dist", "x64", "Release"),
                         output_dir=os.path.join("dist", "release"))
        captured = {}
        with mock.patch.object(self.module.subprocess, "run",
                               side_effect=lambda cmd, check: captured.setdefault("cmd", cmd)):
            self.module.build_installer(args, Path("installer") / "zzxsrv-64.iss",
                                        Path("ISCC.exe"), Path(args.dist_dir))
        defines = captured["cmd"][1:-1]
        dist_define = next(d for d in defines if d.startswith("/DZxDistDir="))
        out_define = next(d for d in defines if d.startswith("/DZxOutDir="))
        self.assertEqual(dist_define, "/DZxDistDir=" + os.path.normpath(
            os.path.abspath(args.dist_dir)))
        self.assertEqual(out_define, "/DZxOutDir=" + os.path.normpath(
            os.path.abspath(args.output_dir)))


if __name__ == "__main__":
    unittest.main()
