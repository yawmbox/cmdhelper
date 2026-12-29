"""
Unit tests for CMDHELPER logic, database, search, and placeholder parsing.
"""

import curses
import unittest
import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch
from cmdhelper_app.db import CommandDatabase, extract_placeholders
from cmdhelper_app.tui import CmdHelperTUI, prompt_add_edit_command, prompt_configure_params


class TestCmdHelper(unittest.TestCase):
    def test_extract_placeholders(self):
        cmd = "rsync -avz -e 'ssh -p {porta}' {sorgente} {utente}@{host_remoto}:{destinazione}"
        placeholders = extract_placeholders(cmd)
        self.assertEqual(placeholders, ["porta", "sorgente", "utente", "host_remoto", "destinazione"])

        # Test deduplication
        cmd_dup = "ping {host} && echo {host}"
        self.assertEqual(extract_placeholders(cmd_dup), ["host"])

        # Test no placeholders
        self.assertEqual(extract_placeholders("ls -l /var/log"), [])

    def test_database_crud(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test_commands.json"
            db = CommandDatabase(file_path=test_file)

            # Check default commands loaded
            self.assertGreater(len(db.commands), 10)
            categories = db.get_categories()
            self.assertIn("Tutti i comandi", categories)
            self.assertIn("Rete & SSH", categories)

            # Test search query
            results = db.filter(query="ping")
            self.assertTrue(any("ping" in c.get("title", "").lower() or "ping" in c.get("command", "").lower() for c in results))

            # Test filter by category
            net_results = db.filter(category="Rete & SSH")
            for c in net_results:
                self.assertEqual(c["category"], "Rete & SSH")

            # Test Add Command
            new_cmd = db.add_command(
                title="Test Backup",
                category="Custom",
                command_str="tar -cvf {archive}.tar {source}",
                description="Test description",
                tags=["test", "backup"]
            )
            self.assertIsNotNone(new_cmd["id"])

            # Reload database from disk
            db2 = CommandDatabase(file_path=test_file)
            found = db2.filter(query="Test Backup")
            self.assertEqual(len(found), 1)
            self.assertEqual(found[0]["command"], "tar -cvf {archive}.tar {source}")

            # Test Update
            cmd_id = new_cmd["id"]
            db2.update_command(cmd_id, {"title": "Test Backup Updated"})
            db3 = CommandDatabase(file_path=test_file)
            found_updated = db3.filter(query="Test Backup Updated")
            self.assertEqual(len(found_updated), 1)

            # Test Delete
            db3.delete_command(cmd_id)
            db4 = CommandDatabase(file_path=test_file)
            found_deleted = db4.filter(query="Test Backup Updated")
            self.assertEqual(len(found_deleted), 0)

    def test_categories_order_and_default(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test_categories.json"
            db = CommandDatabase(file_path=test_file)

            # Even without Custom commands, Custom is first, followed by Tutti i comandi, then sorted others
            categories = db.get_categories()
            self.assertEqual(categories[0], "Custom")
            self.assertEqual(categories[1], "Tutti i comandi")
            self.assertEqual(categories[2:], sorted(categories[2:]))
            self.assertEqual(len(categories), len(set(categories)))
            self.assertEqual(db.filter(category="Custom"), [])

            # After adding a Custom command, Custom is still first without duplicates
            db.add_command(
                title="Mio Comando",
                category="Custom",
                command_str="echo hello",
            )
            categories_after = db.get_categories()
            self.assertEqual(categories_after[0], "Custom")
            self.assertEqual(categories_after[1], "Tutti i comandi")
            self.assertEqual(categories_after.count("Custom"), 1)
            self.assertEqual(categories_after[2:], sorted(categories_after[2:]))
            self.assertEqual(len(db.filter(category="Custom")), 1)
            self.assertEqual(len(db.filter(category="Tutti i comandi")), len(db.commands))

            # TUI defaults to Custom, immediately followed by Tutti i comandi
            with patch("cmdhelper_app.tui.CommandDatabase", return_value=db):
                tui = CmdHelperTUI(None)
                self.assertEqual(tui.selected_cat_idx, 0)
                self.assertEqual(tui.get_current_category(), "Custom")
                self.assertEqual(tui.categories[0], "Custom")
                self.assertEqual(tui.categories[1], "Tutti i comandi")

    def test_prompt_configure_params_modal(self):
        # No placeholders -> returns empty list immediately
        self.assertEqual(prompt_configure_params(None, "ls -la"), [])

        fake_stdscr = MagicMock()
        fake_stdscr.getmaxyx.return_value = (24, 80)
        fake_win = MagicMock()
        # ENTER (default for conteggio), 'd' (desc for conteggio), DOWN, ENTER (default for host), 's' (save)
        fake_win.getch.side_effect = [10, ord('d'), curses.KEY_DOWN, 10, ord('s')]

        with patch("cmdhelper_app.tui.curses.newwin", return_value=fake_win), \
             patch("cmdhelper_app.tui.curses.color_pair", return_value=0), \
             patch("cmdhelper_app.tui.draw_modal_shadow"), \
             patch("cmdhelper_app.tui.draw_box"), \
             patch("cmdhelper_app.tui.safe_addstr"), \
             patch("cmdhelper_app.tui.prompt_input", side_effect=["4", "Numero pacchetti", "8.8.8.8"]):
            result = prompt_configure_params(fake_stdscr, "ping -c {conteggio} {host}")

        self.assertEqual(
            result,
            [
                {"name": "conteggio", "default": "4", "description": "Numero pacchetti"},
                {"name": "host", "default": "8.8.8.8", "description": "Valore per host"},
            ],
        )

        # ESC cancels configuration and returns None
        fake_win_cancel = MagicMock()
        fake_win_cancel.getch.side_effect = [27]
        with patch("cmdhelper_app.tui.curses.newwin", return_value=fake_win_cancel), \
             patch("cmdhelper_app.tui.curses.color_pair", return_value=0), \
             patch("cmdhelper_app.tui.draw_modal_shadow"), \
             patch("cmdhelper_app.tui.draw_box"), \
             patch("cmdhelper_app.tui.safe_addstr"):
            cancelled = prompt_configure_params(fake_stdscr, "ssh {user}@{host}")
        self.assertIsNone(cancelled)

    def test_prompt_add_edit_command_with_param_defaults(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test_params.json"
            db = CommandDatabase(file_path=test_file)
            fake_stdscr = MagicMock()

            configured_params = [
                {"name": "porta", "default": "2222", "description": "Porta SSH"},
                {"name": "host", "default": "10.0.0.1", "description": "Server remoto"},
            ]

            # Add command with placeholders -> saves configured defaults
            with patch(
                "cmdhelper_app.tui.prompt_input",
                side_effect=["SSH Server", "Custom", "ssh -p {porta} {host}", "Connessione rapida", "ssh, server"],
            ), patch("cmdhelper_app.tui.prompt_configure_params", return_value=configured_params) as mock_cfg:
                ok = prompt_add_edit_command(fake_stdscr, db)

            self.assertTrue(ok)
            mock_cfg.assert_called_once_with(fake_stdscr, "ssh -p {porta} {host}", existing_params=None)

            # Verify persisted on disk
            reloaded = CommandDatabase(file_path=test_file)
            saved = reloaded.filter(category="Custom", query="SSH Server")
            self.assertEqual(len(saved), 1)
            self.assertEqual(saved[0]["params"], configured_params)

            # Edit command -> receives existing params and saves updated defaults
            updated_params = [
                {"name": "porta", "default": "2200", "description": "Porta SSH"},
                {"name": "utente", "default": "admin", "description": "Utente SSH"},
                {"name": "host", "default": "10.0.0.1", "description": "Server remoto"},
            ]
            with patch(
                "cmdhelper_app.tui.prompt_input",
                side_effect=["SSH Server", "Custom", "ssh -p {porta} {utente}@{host}", "Connessione rapida", "ssh, server"],
            ), patch("cmdhelper_app.tui.prompt_configure_params", return_value=updated_params) as mock_cfg_edit:
                ok_edit = prompt_add_edit_command(fake_stdscr, reloaded, existing_cmd=saved[0])

            self.assertTrue(ok_edit)
            mock_cfg_edit.assert_called_once_with(
                fake_stdscr,
                "ssh -p {porta} {utente}@{host}",
                existing_params=configured_params,
            )

            reloaded2 = CommandDatabase(file_path=test_file)
            saved_edited = reloaded2.filter(category="Custom", query="SSH Server")
            self.assertEqual(saved_edited[0]["params"], updated_params)

            # Cancelling in parameter modal aborts without modifying DB
            count_before = len(reloaded2.commands)
            with patch(
                "cmdhelper_app.tui.prompt_input",
                side_effect=["Annullato", "Custom", "echo {msg}", "", ""],
            ), patch("cmdhelper_app.tui.prompt_configure_params", return_value=None):
                ok_cancel = prompt_add_edit_command(fake_stdscr, reloaded2)

            self.assertFalse(ok_cancel)
            self.assertEqual(len(reloaded2.commands), count_before)

            # Command without placeholders skips parameter modal
            with patch(
                "cmdhelper_app.tui.prompt_input",
                side_effect=["Uptime", "Custom", "uptime", "Mostra uptime", "sys"],
            ), patch("cmdhelper_app.tui.prompt_configure_params") as mock_cfg_none:
                ok_no_params = prompt_add_edit_command(fake_stdscr, reloaded2)

            self.assertTrue(ok_no_params)
            mock_cfg_none.assert_not_called()


if __name__ == "__main__":
    unittest.main()
