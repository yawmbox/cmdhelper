"""
Unit tests for CMDHELPER logic, database, search, and placeholder parsing.
"""

import curses
import unittest
import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch
from cmdhelper_app.db import CommandDatabase, extract_placeholders
from cmdhelper_app.tui import (
    CmdHelperTUI,
    prompt_add_edit_command,
    prompt_configure_params,
    prompt_parameter_values,
)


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

    def test_move_command_and_tui_reorder(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test_reorder.json"
            db = CommandDatabase(file_path=test_file)

            # Add 3 Custom commands (inserted at index 0, so order is C3, C2, C1)
            c1 = db.add_command(title="Cmd 1", category="Custom", command_str="echo 1")
            c2 = db.add_command(title="Cmd 2", category="Custom", command_str="echo 2")
            c3 = db.add_command(title="Cmd 3", category="Custom", command_str="echo 3")

            # Record original order of another category to ensure it's untouched
            git_before = [c["id"] for c in db.filter(category="Git")]

            # Move C3 down within Custom -> C2, C3, C1
            self.assertTrue(db.move_command(c3["id"], 1, category="Custom"))
            custom_ids = [c["id"] for c in db.filter(category="Custom")]
            self.assertEqual(custom_ids, [c2["id"], c3["id"], c1["id"]])

            # Boundary checks: cannot move top item up or bottom item down
            self.assertFalse(db.move_command(c2["id"], -1, category="Custom"))
            self.assertFalse(db.move_command(c1["id"], 1, category="Custom"))

            # Verify persistence on disk and unrelated category untouched
            reloaded = CommandDatabase(file_path=test_file)
            self.assertEqual([c["id"] for c in reloaded.filter(category="Custom")], [c2["id"], c3["id"], c1["id"]])
            self.assertEqual([c["id"] for c in reloaded.filter(category="Git")], git_before)

            # Test TUI reorder flow: SPACE -> DOWN -> DOWN -> SPACE persists
            with patch("cmdhelper_app.tui.CommandDatabase", return_value=reloaded):
                tui = CmdHelperTUI(None)
                self.assertEqual(tui.get_current_category(), "Custom")
                tui.selected_cmd_idx = 0  # C2

                # Blocked when search query is active
                tui.active_panel = "commands"
                tui.query = "Cmd"
                self.assertFalse(tui.start_reorder_mode(tui.get_filtered_commands()))
                self.assertFalse(tui.reorder_mode)
                tui.query = ""

                # Start reorder mode on C2 (index 0)
                self.assertTrue(tui.start_reorder_mode(tui.get_filtered_commands()))
                self.assertTrue(tui.reorder_mode)
                self.assertEqual(tui.reorder_target, "commands")

                # Move C2 down twice -> C3, C1, C2
                tui.handle_reorder_input(curses.KEY_DOWN, tui.get_filtered_commands())
                self.assertEqual(tui.selected_cmd_idx, 1)
                tui.handle_reorder_input(curses.KEY_DOWN, tui.get_filtered_commands())
                self.assertEqual(tui.selected_cmd_idx, 2)

                # Press SPACE to fix & save
                tui.handle_reorder_input(ord(' '), tui.get_filtered_commands())
                self.assertFalse(tui.reorder_mode)

                reloaded_after = CommandDatabase(file_path=test_file)
                self.assertEqual(
                    [c["id"] for c in reloaded_after.filter(category="Custom")],
                    [c3["id"], c1["id"], c2["id"]],
                )

                # Start reorder mode on C2 (index 2), move up, then press ESC -> restores original order
                self.assertTrue(tui.start_reorder_mode(tui.get_filtered_commands()))
                tui.handle_reorder_input(curses.KEY_UP, tui.get_filtered_commands())
                self.assertEqual(tui.selected_cmd_idx, 1)
                tui.handle_reorder_input(27, tui.get_filtered_commands())  # ESC
                self.assertFalse(tui.reorder_mode)
                self.assertEqual(tui.selected_cmd_idx, 2)
                self.assertEqual(
                    [c["id"] for c in tui.db.filter(category="Custom")],
                    [c3["id"], c1["id"], c2["id"]],
                )

    def test_move_category_and_tui_category_reorder(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test_cat_reorder.json"
            db = CommandDatabase(file_path=test_file)

            initial_cats = db.get_categories()
            self.assertEqual(initial_cats[0], "Custom")
            self.assertEqual(initial_cats[1], "Tutti i comandi")
            git_idx = initial_cats.index("Git")

            # Move Git up one slot via DB API and verify persistence
            self.assertTrue(db.move_category("Git", -1))
            moved_cats = db.get_categories()
            self.assertEqual(moved_cats.index("Git"), git_idx - 1)

            # Boundary checks
            self.assertFalse(db.move_category(moved_cats[0], -1))
            self.assertFalse(db.move_category(moved_cats[-1], 1))

            # Persisted across reload, and new categories append cleanly at the end
            reloaded = CommandDatabase(file_path=test_file)
            self.assertEqual(reloaded.get_categories(), moved_cats)
            reloaded.add_command(title="Docker ps", category="Docker", command_str="docker ps")
            self.assertEqual(reloaded.get_categories()[-1], "Docker")
            self.assertEqual(reloaded.get_categories()[:-1], moved_cats)

            # Test TUI category reorder flow: SPACE -> UP -> SPACE saves
            with patch("cmdhelper_app.tui.CommandDatabase", return_value=reloaded):
                tui = CmdHelperTUI(None)
                tui.active_panel = "categories"
                docker_idx = tui.categories.index("Docker")
                tui.selected_cat_idx = docker_idx

                self.assertTrue(tui.start_reorder_mode(tui.get_filtered_commands()))
                self.assertTrue(tui.reorder_mode)
                self.assertEqual(tui.reorder_target, "categories")

                tui.handle_reorder_input(curses.KEY_UP, tui.get_filtered_commands())
                tui.handle_reorder_input(curses.KEY_UP, tui.get_filtered_commands())
                self.assertEqual(tui.selected_cat_idx, docker_idx - 2)
                self.assertEqual(tui.categories[tui.selected_cat_idx], "Docker")

                # SPACE saves new category order
                tui.handle_reorder_input(ord(' '), tui.get_filtered_commands())
                self.assertFalse(tui.reorder_mode)
                self.assertIsNone(tui.reorder_target)

                reloaded2 = CommandDatabase(file_path=test_file)
                self.assertEqual(reloaded2.get_categories().index("Docker"), docker_idx - 2)

                # SPACE -> DOWN -> ESC restores previous order and index
                expected_before_cancel = list(tui.categories)
                saved_idx = tui.selected_cat_idx
                self.assertTrue(tui.start_reorder_mode(tui.get_filtered_commands()))
                tui.handle_reorder_input(curses.KEY_DOWN, tui.get_filtered_commands())
                self.assertEqual(tui.selected_cat_idx, saved_idx + 1)
                tui.handle_reorder_input(27, tui.get_filtered_commands())  # ESC
                self.assertFalse(tui.reorder_mode)
                self.assertEqual(tui.selected_cat_idx, saved_idx)
                self.assertEqual(tui.categories, expected_before_cancel)

    def test_parameter_values_modal_no_right_border_overflow(self):
        fake_stdscr = MagicMock()
        fake_stdscr.getmaxyx.return_value = (24, 80)  # box_w = 76, inner width = 72
        fake_win = MagicMock()
        fake_win.getch.side_effect = [27]  # ESC immediately

        recorded_calls = []

        def capture_addstr(win, y, x, text, attr=0, max_w=-1):
            recorded_calls.append((y, x, text, max_w))

        cmd_data = {
            "title": "javascript-obfuscator",
            "command": "javascript-obfuscator {source} --output {dest}",
            "params": [
                {"name": "source", "default": "", "description": "Valore per source"},
                {"name": "dest", "default": "", "description": "Valore per dest"},
            ],
        }

        with patch("cmdhelper_app.tui.curses.newwin", return_value=fake_win), \
             patch("cmdhelper_app.tui.curses.color_pair", return_value=0), \
             patch("cmdhelper_app.tui.draw_modal_shadow"), \
             patch("cmdhelper_app.tui.draw_box"), \
             patch("cmdhelper_app.tui.safe_addstr", side_effect=capture_addstr):
            res = prompt_parameter_values(fake_stdscr, cmd_data)

        self.assertIsNone(res)
        box_w = 76
        # Every text rendered inside the modal must fit strictly inside right border (x + effective_len <= box_w - 2)
        for y, x, text, max_w in recorded_calls:
            eff_len = len(text) if max_w <= 0 else min(len(text), max_w)
            self.assertLessEqual(
                x + eff_len,
                box_w - 2,
                f"Overflow at row {y}, col {x}: {text!r} (len={len(text)}, max_w={max_w})",
            )
        # Verify the shortcuts hint fits completely without truncation at 80 cols
        footer_texts = [t for _, _, t, _ in recorded_calls if "[ESC] Annulla" in t]
        self.assertEqual(len(footer_texts), 1)
        self.assertLessEqual(len(footer_texts[0]), box_w - 4)

    def test_category_crud_db_and_tui(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test_cat_crud.json"
            db = CommandDatabase(file_path=test_file)

            # 1. Create empty category -> persists across reload
            self.assertTrue(db.add_category("Docker"))
            self.assertIn("Docker", db.get_categories())
            # Case-insensitive duplicates rejected (including protected categories)
            self.assertFalse(db.add_category("docker"))
            self.assertFalse(db.add_category("custom"))
            self.assertFalse(db.add_category("   "))

            reloaded = CommandDatabase(file_path=test_file)
            self.assertIn("Docker", reloaded.get_categories())
            self.assertEqual(reloaded.filter(category="Docker"), [])

            # Add a command in Docker and reorder Docker so category_order is populated
            reloaded.add_command(title="Container attivi", category="Docker", command_str="docker ps")
            reloaded.move_category("Docker", -1)
            docker_pos = reloaded.get_categories().index("Docker")

            # 2. Rename category -> updates commands, custom_categories, and keeps exact position in category_order
            self.assertFalse(reloaded.rename_category("Custom", "MyCustom"))
            self.assertFalse(reloaded.rename_category("Tutti i comandi", "All"))
            self.assertFalse(reloaded.rename_category("Docker", "git"))  # collision
            self.assertTrue(reloaded.rename_category("Docker", "Containers"))

            reloaded2 = CommandDatabase(file_path=test_file)
            self.assertNotIn("Docker", reloaded2.get_categories())
            self.assertEqual(reloaded2.get_categories().index("Containers"), docker_pos)
            self.assertEqual(len(reloaded2.filter(category="Containers")), 1)

            # Case-only rename on the same category is allowed
            self.assertTrue(reloaded2.rename_category("Containers", "CONTAINERS"))
            self.assertIn("CONTAINERS", reloaded2.get_categories())

            # 3. Delete category moving commands to Custom (safe default)
            self.assertFalse(reloaded2.delete_category("Custom"))
            self.assertFalse(reloaded2.delete_category("Tutti i comandi"))
            custom_before = len(reloaded2.filter(category="Custom"))
            self.assertTrue(reloaded2.delete_category("CONTAINERS", delete_commands=False))

            reloaded3 = CommandDatabase(file_path=test_file)
            self.assertNotIn("CONTAINERS", reloaded3.get_categories())
            self.assertEqual(len(reloaded3.filter(category="Custom")), custom_before + 1)

            # 4. Delete category permanently removing its commands
            reloaded3.add_category("TempCat")
            reloaded3.add_command(title="Temp cmd", category="TempCat", command_str="echo temp")
            self.assertTrue(reloaded3.delete_category("TempCat", delete_commands=True))
            reloaded4 = CommandDatabase(file_path=test_file)
            self.assertNotIn("TempCat", reloaded4.get_categories())
            self.assertEqual(reloaded4.filter(query="Temp cmd"), [])

            # 5. TUI handlers for Create / Rename / Delete (protected, empty, move, delete-all)
            with patch("cmdhelper_app.tui.CommandDatabase", return_value=reloaded4):
                tui = CmdHelperTUI(MagicMock())
                tui.active_panel = "categories"

                # Create via TUI -> selects new category
                with patch("cmdhelper_app.tui.prompt_input", return_value="Kubernetes"):
                    self.assertTrue(tui.handle_add_category())
                self.assertEqual(tui.get_current_category(), "Kubernetes")

                # Rename via TUI -> keeps selection on renamed category
                with patch("cmdhelper_app.tui.prompt_input", return_value="K8s"):
                    self.assertTrue(tui.handle_rename_category())
                self.assertEqual(tui.get_current_category(), "K8s")

                # Delete empty category via TUI
                with patch("cmdhelper_app.tui.prompt_input", return_value="si"):
                    self.assertTrue(tui.handle_delete_category())
                self.assertNotIn("K8s", tui.categories)

                # Protected category rename/delete blocked without prompt
                tui.selected_cat_idx = tui.categories.index("Custom")
                self.assertFalse(tui.handle_rename_category())
                self.assertFalse(tui.handle_delete_category())

                # Delete non-empty category with 'sposta' moves commands to Custom
                tui.db.add_category("Backup")
                tui.db.add_command(title="My Backup", category="Backup", command_str="tar -cf b.tar .")
                tui.categories = tui.db.get_categories()
                tui.selected_cat_idx = tui.categories.index("Backup")
                custom_count_before = len(tui.db.filter(category="Custom"))
                with patch("cmdhelper_app.tui.prompt_input", return_value="sposta"):
                    self.assertTrue(tui.handle_delete_category())
                self.assertNotIn("Backup", tui.categories)
                self.assertEqual(len(tui.db.filter(category="Custom")), custom_count_before + 1)

                # Delete non-empty category with 'elimina' removes category and its commands
                tui.db.add_category("Scratch")
                tui.db.add_command(title="Scratch Cmd", category="Scratch", command_str="echo x")
                tui.categories = tui.db.get_categories()
                tui.selected_cat_idx = tui.categories.index("Scratch")
                with patch("cmdhelper_app.tui.prompt_input", return_value="elimina"):
                    self.assertTrue(tui.handle_delete_category())
                self.assertNotIn("Scratch", tui.categories)
                self.assertEqual(tui.db.filter(query="Scratch Cmd"), [])


if __name__ == "__main__":
    unittest.main()
