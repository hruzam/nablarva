"""POINT 15, Cartan-owned vendor layout and bind guards; no process is started."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import support
from relaytest import sandbox


def make_vendor(root: Path) -> Path:
    for name in ("bin/codex", "bin/codex-code-mode-host", "codex-path/rg", "codex-resources/bwrap"):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("fixture executable, never run\n")
        path.chmod(0o755)
    (root / "codex-package.json").write_text("{}\n")
    (root / "codex-resources/voice").mkdir()
    (root / "codex-resources/voice/asset").write_text("fixture resource\n")
    return root / "bin/codex"


class VendorGuards(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.binary = make_vendor(self.root / "vendor")

    def command(self, binaries=None):
        with patch.object(sandbox, "cli_binaries", return_value={"codex": self.binary}):
            return sandbox.sandbox_command(self.root, ["/bin/true"], binaries or {"codex": self.binary})

    def test_whole_vendor_is_bound_and_bin_leads_path(self):
        command = self.command()
        binds = [command[i + 1:i + 3] for i, arg in enumerate(command) if arg == "--ro-bind"]
        self.assertIn([str(self.binary.parent.parent), str(sandbox.SANDBOX_CODEX_VENDOR)], binds)
        self.assertNotIn([str(self.binary), "/home/hruzam/relaytest-bin/codex"], binds)
        index = next(i for i, value in enumerate(command) if value == "--setenv" and command[i + 1] == "PATH")
        self.assertEqual(command[index + 2].split(":")[0], str(sandbox.SANDBOX_CODEX_VENDOR / "bin"))
        self.assertIn(str(sandbox.SANDBOX_CODE / "landlock.py"), command)

    def test_claude_keeps_its_single_file_bind(self):
        claude = self.root / "claude"
        claude.write_text("fixture")
        claude.chmod(0o755)
        command = self.command({"codex": self.binary, "claude": claude})
        index = command.index(str(claude))
        self.assertEqual(command[index - 1:index + 2], ["--ro-bind", str(claude), "/home/hruzam/relaytest-bin/claude"])

    def test_rejects_a_vendor_not_from_the_resolved_codex(self):
        other = make_vendor(self.root / "other-vendor")
        with self.assertRaisesRegex(ValueError, "resolved Codex"):
            self.command({"codex": other})

    def test_rejects_missing_or_nonexecutable_helper(self):
        helper = self.binary.parent / "codex-code-mode-host"
        helper.chmod(0o644)
        with self.assertRaises(ValueError):
            self.command()
        helper.unlink()
        with self.assertRaises(ValueError):
            self.command()

    def test_rejects_a_nonregular_required_program(self):
        helper = self.binary.parent / "codex-code-mode-host"
        helper.unlink()
        helper.mkdir()
        with self.assertRaises(ValueError):
            self.command()

    def test_rejects_a_nonexecutable_main_program(self):
        self.binary.chmod(0o644)
        with self.assertRaises(ValueError):
            self.command()

    def test_rejects_a_required_program_symlink_outside_the_vendor(self):
        outside = self.root / "outside-program"
        outside.write_text("fixture")
        outside.chmod(0o755)
        helper = self.binary.parent / "codex-code-mode-host"
        helper.unlink()
        helper.symlink_to(outside)
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.command()

    def test_rejects_resource_symlinks_that_escape_the_vendor(self):
        (self.binary.parent.parent / "codex-resources/escape").symlink_to(self.root)
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.command()

    def test_accepts_relative_resource_links_wholly_inside_the_vendor(self):
        assets = self.binary.parent.parent / "codex-resources/voice"
        (assets / "link").symlink_to("asset")
        self.command()

    def test_rejects_absolute_resource_links_even_to_an_internal_host_path(self):
        assets = self.binary.parent.parent / "codex-resources/voice"
        (assets / "link").symlink_to(assets / "asset")
        with self.assertRaisesRegex(ValueError, "absolute host path"):
            self.command()

    def test_rejects_dangling_resource_links(self):
        (self.binary.parent.parent / "dangling").symlink_to("missing")
        with self.assertRaises(ValueError):
            self.command()

    def test_rejects_special_files_in_the_vendor(self):
        os.mkfifo(self.binary.parent.parent / "fifo")
        with self.assertRaisesRegex(ValueError, "regular"):
            self.command()

    def test_rejects_a_noncanonical_codex_input(self):
        alias = self.root / "alias"
        alias.symlink_to(self.binary.parent.parent, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.command({"codex": alias / "bin/codex"})


class InstalledResolution(unittest.TestCase):
    def test_npm_resolution_returns_the_real_vendor_executable(self):
        with tempfile.TemporaryDirectory() as scratch:
            package = Path(scratch) / "codex-package"
            (package / "bin").mkdir(parents=True)
            entry = package / "bin/codex.js"
            entry.write_text("fixture")
            vendor = package / "node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl"
            native = make_vendor(vendor)
            with patch.object(sandbox.shutil, "which", side_effect=lambda name: str(entry) if name == "codex" else None), \
                    patch.object(sandbox.platform, "machine", return_value="x86_64"):
                self.assertEqual(sandbox.cli_binaries(), {"codex": native})
                outside = Path(scratch) / "outside"
                outside.write_text("fixture")
                outside.chmod(0o755)
                native.unlink()
                native.symlink_to(outside)
                with self.assertRaises(ValueError):
                    sandbox.cli_binaries()


if __name__ == "__main__":
    unittest.main()
