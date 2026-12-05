# ==============================================================================
# Program: launcher_test.py
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 19, 2026
# Purpose: Unit test suite for the Holy Order launcher daemon. Verifies command-line argument routing, single-instance file lock arbitration, Hyprland window focus dispatches, and mock asset directory tree validation.
# ==============================================================================
"""Check menu routing and cross-mission locking without opening a desktop window."""
import fcntl
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, Mock

SOURCE = Path(__file__).resolve().parents[1] / "launch-holy-order.py"
spec = importlib.util.spec_from_file_location("holy_launcher", SOURCE)
launcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(launcher)


class LauncherTest(unittest.TestCase):
    # Test Setup: Initialize temporary environment and mock game asset tree
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        for name in ["tools/godot", "project.godot", "scenes/menu.tscn", "scripts/menu.gd",
                     "scenes/main.tscn", "scenes/ardennes.tscn", "scenes/omaha.tscn",
                     "scripts/game.gd", "scripts/ardennes/battle.gd", "scripts/omaha/battle.gd"]:
            file = self.base / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.touch()
        self.runtime = self.base / "runtime"
        self.patches = patch.multiple(launcher, BASE=self.base, ENGINE=self.base / "tools/godot", RUNTIME=self.runtime)
        self.patches.start()
        self.addCleanup(self.patches.stop)

    # Test 1: Verify all campaign shortcuts open unified menu scene
    def test_every_legacy_shortcut_opens_same_menu(self):
        for mission in ("ardennes", "desert", "omaha"):
            child = Mock(pid=12345)
            child.wait.return_value = 0
            with patch("sys.argv", [str(SOURCE), "--mission", mission]), patch.object(launcher.subprocess, "Popen", return_value=child) as start:
                self.assertEqual(launcher.main(), 0)
            command = start.call_args.args[0]
            self.assertIn("res://scenes/menu.tscn", command)
            self.assertIn("--preferred-mission=" + mission, command)
            self.assertTrue((self.runtime / "main/process.json").exists())
            self.assertFalse((self.runtime / mission).exists())

    # Test 2: Verify existing running instance is focused rather than spawning duplicate
    def test_second_shortcut_focuses_running_main_instead_of_loading_another_game(self):
        folder = self.runtime / "main"
        folder.mkdir(parents=True)
        with (folder / "launch.lock").open("a") as held:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with patch("sys.argv", [str(SOURCE), "--mission", "desert"]), patch.object(launcher, "focus_existing") as focus, patch.object(launcher.subprocess, "Popen") as start:
                self.assertEqual(launcher.main(), 0)
                focus.assert_called_once_with(folder)
                start.assert_not_called()

    # Test 3: Verify backward compatibility with pre-update legacy locks
    def test_running_pre_update_mission_is_also_respected(self):
        folder = self.runtime / "ardennes"
        folder.mkdir(parents=True)
        with (folder / "launch.lock").open("a") as held:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with patch("sys.argv", [str(SOURCE)]), patch.object(launcher, "focus_existing") as focus, patch.object(launcher.subprocess, "Popen") as start:
                self.assertEqual(launcher.main(), 0)
                focus.assert_called_once_with(folder)
                start.assert_not_called()

    # Test 4: Verify focus_existing rejects non-hex window addresses
    def test_focus_existing_rejects_malformed_address(self):
        folder = self.runtime / "main"
        folder.mkdir(parents=True)
        (folder / "process.json").write_text('{"game_pid": 4242}\n')
        clients_json = '[{"pid": 4242, "address": "0x123; rm -rf /"}, {"pid": 4242, "address": ""}]'
        with patch.object(launcher.shutil, "which", return_value="/usr/bin/hyprctl"), \
             patch.object(launcher.subprocess, "check_output", return_value=clients_json), \
             patch.object(launcher.subprocess, "run") as run_mock:
            launcher.focus_existing(folder)
            run_mock.assert_not_called()

    # Test 5: Verify focus_existing dispatches focus for valid hex addresses
    def test_focus_existing_dispatches_valid_hex_address(self):
        folder = self.runtime / "main"
        folder.mkdir(parents=True)
        (folder / "process.json").write_text('{"game_pid": 4242}\n')
        clients_json = '[{"pid": 4242, "address": "0x55a1b2c3"}]'
        with patch.object(launcher.shutil, "which", return_value="/usr/bin/hyprctl"), \
             patch.object(launcher.subprocess, "check_output", return_value=clients_json), \
             patch.object(launcher.subprocess, "run") as run_mock:
            launcher.focus_existing(folder)
            run_mock.assert_called_once()
            cmd = run_mock.call_args.args[0]
            self.assertEqual(cmd[0:2], ["hyprctl", "dispatch"])
            self.assertIn("0x55a1b2c3", cmd[2])


if __name__ == "__main__":
    unittest.main()
