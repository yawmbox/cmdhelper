"""
Data access layer for CMDHELPER.
Manages persistent JSON storage at ~/.config/cmdhelper/commands.json.
"""

import json
import os
import re
import uuid
from pathlib import Path
from typing import List, Dict, Any, Optional
from .default_commands import DEFAULT_COMMANDS


def get_config_dir() -> Path:
    config_home = os.environ.get("XDG_CONFIG_HOME")
    if config_home:
        path = Path(config_home) / "cmdhelper"
    else:
        path = Path.home() / ".config" / "cmdhelper"
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_commands_file_path() -> Path:
    return get_config_dir() / "commands.json"


def extract_placeholders(command_str: str) -> List[str]:
    """
    Extracts parameter placeholder names from a command string.
    E.g. "ping -c {count} {host}" -> ["count", "host"]
    """
    matches = re.findall(r"\{([a-zA-Z0-9_]+)\}", command_str)
    # Deduplicate preserving order
    seen = set()
    result = []
    for m in matches:
        if m not in seen:
            seen.add(m)
            result.append(m)
    return result


PROTECTED_CATEGORIES = ("Custom", "Tutti i comandi")


class CommandDatabase:
    def __init__(self, file_path: Optional[Path] = None):
        self.file_path = file_path or get_commands_file_path()
        self.commands: List[Dict[str, Any]] = []
        self.category_order: List[str] = []
        self.custom_categories: List[str] = []
        self.load()

    def load(self) -> None:
        """Loads commands, custom categories, and optional category order from JSON."""
        if not self.file_path.exists():
            self.commands = list(DEFAULT_COMMANDS)
            self.category_order = []
            self.custom_categories = []
            self.save()
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict) and "commands" in data:
                    self.commands = data["commands"]
                    raw_order = data.get("category_order", [])
                    self.category_order = [
                        cat.strip() for cat in raw_order
                        if isinstance(cat, str) and cat.strip()
                    ] if isinstance(raw_order, list) else []
                    raw_custom = data.get("custom_categories", [])
                    self.custom_categories = [
                        cat.strip() for cat in raw_custom
                        if isinstance(cat, str) and cat.strip() and cat.strip() not in PROTECTED_CATEGORIES
                    ] if isinstance(raw_custom, list) else []
                elif isinstance(data, list):
                    self.commands = data
                    self.category_order = []
                    self.custom_categories = []
                else:
                    self.commands = list(DEFAULT_COMMANDS)
                    self.category_order = []
                    self.custom_categories = []
        except Exception:
            # Fallback to default commands if corrupt
            self.commands = list(DEFAULT_COMMANDS)
            self.category_order = []
            self.custom_categories = []
            self.save()

    def save(self) -> None:
        """Saves current command list and optional category metadata to JSON file."""
        data: Dict[str, Any] = {
            "version": 1,
            "commands": self.commands
        }
        if self.category_order:
            data["category_order"] = self.category_order
        if self.custom_categories:
            data["custom_categories"] = self.custom_categories
        temp_file = self.file_path.with_suffix(".tmp")
        with open(temp_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        temp_file.replace(self.file_path)

    def get_categories(self) -> List[str]:
        """Returns ordered list of distinct category names, honoring any custom category_order."""
        present = set(PROTECTED_CATEGORIES)
        for cat in self.custom_categories:
            clean = cat.strip()
            if clean:
                present.add(clean)
        for cmd in self.commands:
            cat = cmd.get("category", "Generale").strip()
            if cat:
                present.add(cat)

        ordered: List[str] = []
        seen = set()
        for cat in self.category_order:
            if cat in present and cat not in seen:
                ordered.append(cat)
                seen.add(cat)

        for default_cat in PROTECTED_CATEGORIES:
            if default_cat in present and default_cat not in seen:
                ordered.append(default_cat)
                seen.add(default_cat)

        remaining = sorted(c for c in present if c not in seen)
        return ordered + remaining

    def filter(self, category: Optional[str] = None, query: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Filters commands by category and/or free-text query.
        """
        results = list(self.commands)

        if category and category != "Tutti i comandi":
            results = [c for c in results if c.get("category", "Generale").strip() == category]

        if query:
            q = query.lower().strip()
            filtered = []
            for cmd in results:
                title = cmd.get("title", "").lower()
                cmd_str = cmd.get("command", "").lower()
                desc = cmd.get("description", "").lower()
                cat = cmd.get("category", "").lower()
                tags = [t.lower() for t in cmd.get("tags", [])]

                if (q in title or q in cmd_str or q in desc or q in cat or any(q in t for t in tags)):
                    filtered.append(cmd)
            results = filtered

        return results

    def add_command(
        self,
        title: str,
        category: str,
        command_str: str,
        description: str = "",
        tags: Optional[List[str]] = None,
        params: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """Adds a new command entry."""
        cmd_id = f"custom_{uuid.uuid4().hex[:8]}"

        # Auto-extract params if not explicitly provided
        placeholders = extract_placeholders(command_str)
        if params is None:
            params = [{"name": p, "default": "", "description": f"Valore per {p}"} for p in placeholders]
        else:
            # Sync params with placeholders
            existing_names = {p["name"]: p for p in params}
            params = [
                existing_names.get(p, {"name": p, "default": "", "description": f"Valore per {p}"})
                for p in placeholders
            ]

        new_cmd = {
            "id": cmd_id,
            "title": title.strip() or "Comando personalizzato",
            "category": category.strip() or "Custom",
            "command": command_str.strip(),
            "description": description.strip(),
            "tags": tags or [],
            "params": params
        }
        self.commands.insert(0, new_cmd)
        self.save()
        return new_cmd

    def update_command(self, cmd_id: str, updated_data: Dict[str, Any]) -> bool:
        """Updates an existing command by ID."""
        for i, cmd in enumerate(self.commands):
            if cmd.get("id") == cmd_id:
                # Update params if command string changed
                if "command" in updated_data:
                    placeholders = extract_placeholders(updated_data["command"])
                    existing_params = {p["name"]: p for p in updated_data.get("params", cmd.get("params", []))}
                    updated_data["params"] = [
                        existing_params.get(p, {"name": p, "default": "", "description": f"Valore per {p}"})
                        for p in placeholders
                    ]
                cmd.update(updated_data)
                self.commands[i] = cmd
                self.save()
                return True
        return False

    def delete_command(self, cmd_id: str) -> bool:
        """Deletes a command by ID."""
        for i, cmd in enumerate(self.commands):
            if cmd.get("id") == cmd_id:
                del self.commands[i]
                self.save()
                return True
        return False

    def move_command(
        self,
        cmd_id: str,
        direction: int,
        category: Optional[str] = None,
        save: bool = True,
        cmd_ref: Optional[Dict[str, Any]] = None,
    ) -> bool:
        """
        Moves a command one slot up (direction < 0) or down (direction > 0)
        within the given category (or across all commands when category is None
        or 'Tutti i comandi'), preserving the relative order of other categories.
        Returns True if the command was moved, False otherwise.
        """
        if direction == 0:
            return False

        if category and category != "Tutti i comandi":
            scoped_indices = [
                i for i, c in enumerate(self.commands)
                if c.get("category", "Generale").strip() == category
            ]
        else:
            scoped_indices = list(range(len(self.commands)))

        pos_in_scope = None
        if cmd_ref is not None:
            for pos, db_idx in enumerate(scoped_indices):
                if self.commands[db_idx] is cmd_ref:
                    pos_in_scope = pos
                    break
        if pos_in_scope is None:
            for pos, db_idx in enumerate(scoped_indices):
                if self.commands[db_idx].get("id") == cmd_id:
                    pos_in_scope = pos
                    break

        if pos_in_scope is None:
            return False

        target_pos = pos_in_scope - 1 if direction < 0 else pos_in_scope + 1
        if target_pos < 0 or target_pos >= len(scoped_indices):
            return False

        idx_a = scoped_indices[pos_in_scope]
        idx_b = scoped_indices[target_pos]
        self.commands[idx_a], self.commands[idx_b] = self.commands[idx_b], self.commands[idx_a]

        if save:
            self.save()
        return True

    def move_category(self, category_name: str, direction: int, save: bool = True) -> bool:
        """
        Moves a category one slot up (direction < 0) or down (direction > 0)
        in the category display order. Returns True if moved, False otherwise.
        """
        if direction == 0:
            return False

        categories = self.get_categories()
        if category_name not in categories:
            return False

        pos = categories.index(category_name)
        target_pos = pos - 1 if direction < 0 else pos + 1
        if target_pos < 0 or target_pos >= len(categories):
            return False

        categories[pos], categories[target_pos] = categories[target_pos], categories[pos]
        self.category_order = categories

        if save:
            self.save()
        return True

    def add_category(self, name: str) -> bool:
        """
        Creates a new persistent category (remains visible even when empty).
        Returns True if created, False if invalid or already existing (case-insensitive).
        """
        clean = name.strip()
        if not clean:
            return False

        existing_lower = {c.lower() for c in self.get_categories()}
        if clean.lower() in existing_lower:
            return False

        self.custom_categories.append(clean)
        if self.category_order and clean not in self.category_order:
            self.category_order.append(clean)
        self.save()
        return True

    def rename_category(self, old_name: str, new_name: str) -> bool:
        """
        Renames an existing non-protected category, updating all commands in it
        as well as custom_categories and category_order.
        Returns True if renamed, False otherwise.
        """
        if old_name in PROTECTED_CATEGORIES:
            return False

        clean_new = new_name.strip()
        if not clean_new or clean_new == old_name:
            return False

        categories = self.get_categories()
        if old_name not in categories:
            return False

        # Prevent collision with any other existing category (case-insensitive),
        # while still allowing case-only fixes on the same category.
        other_lower = {c.lower() for c in categories if c != old_name}
        if clean_new.lower() in other_lower:
            return False

        for cmd in self.commands:
            if cmd.get("category", "Generale").strip() == old_name:
                cmd["category"] = clean_new

        if old_name in self.custom_categories:
            updated_custom: List[str] = []
            for cat in self.custom_categories:
                mapped = clean_new if cat == old_name else cat
                if mapped not in updated_custom:
                    updated_custom.append(mapped)
            self.custom_categories = updated_custom

        if old_name in self.category_order:
            updated_order: List[str] = []
            for cat in self.category_order:
                mapped = clean_new if cat == old_name else cat
                if mapped not in updated_order:
                    updated_order.append(mapped)
            self.category_order = updated_order

        self.save()
        return True

    def delete_category(self, name: str, delete_commands: bool = False) -> bool:
        """
        Deletes a non-protected category.
        If delete_commands is False (default), commands in the category are moved to 'Custom'.
        If delete_commands is True, commands in the category are permanently removed.
        Returns True if deleted, False otherwise.
        """
        if name in PROTECTED_CATEGORIES:
            return False

        if name not in self.get_categories():
            return False

        if delete_commands:
            self.commands = [
                c for c in self.commands
                if c.get("category", "Generale").strip() != name
            ]
        else:
            for cmd in self.commands:
                if cmd.get("category", "Generale").strip() == name:
                    cmd["category"] = "Custom"

        self.custom_categories = [c for c in self.custom_categories if c != name]
        self.category_order = [c for c in self.category_order if c != name]
        self.save()
        return True
