"""
Curses-based Interactive Terminal User Interface (TUI) for CMDHELPER.
Handles panels, search bar, command selection, parameter entry modal,
custom command editor, help modal, and keyboard input loop.
"""

import curses
import curses.textpad
import datetime
import socket
import sys
import os
import re
from typing import List, Dict, Any, Optional, Tuple
from . import __version__
from .db import CommandDatabase, extract_placeholders
from .i18n import (
    LANGUAGE_NAMES,
    SUPPORTED_LANGUAGES,
    get_all_commands_label,
    is_all_commands_category,
    is_protected_category,
    localize_param_description,
    t,
)
from .runner import run_command_in_terminal

HELP_CREDITS_START_YEAR = 2026
HELP_CREDITS_AUTHOR = "Pietro Bisignano - pietro.bisignano@etik.com"


def get_help_credits(current_year: Optional[int] = None) -> str:
    """Returns dynamic author credits ('2026 - ...' in 2026, '2026/<year> - ...' from 2027 onward)."""
    year = current_year if current_year is not None else datetime.date.today().year
    year_span = f"{HELP_CREDITS_START_YEAR}/{year}" if year > HELP_CREDITS_START_YEAR else str(HELP_CREDITS_START_YEAR)
    return f"{year_span} - {HELP_CREDITS_AUTHOR}"


HELP_CREDITS = get_help_credits()


def get_short_hostname() -> str:
    """Returns the concise local hostname (without FQDN domain) for display in the TUI topbar."""
    host = ""
    try:
        host = socket.gethostname()
    except OSError:
        pass
    if not host and hasattr(os, "uname"):
        try:
            host = os.uname().nodename
        except OSError:
            pass
    short = host.strip().split(".")[0].strip() if host else ""
    return short or "localhost"


def wrap_footer_shortcuts(shortcuts: str, max_w: int, max_lines: int = 2) -> List[str]:
    """
    Wraps a double-space-separated hotkey footer across 1..max_lines rows without
    splitting individual '[KEY] Label' items. Uses 1 row when everything fits on wide
    terminals, and cleanly wraps onto 2 rows on compact (e.g. 80-col) terminals so
    every hotkey remains visible.
    """
    if max_w <= 0:
        return [""]
    text = shortcuts.strip()
    if len(text) <= max_w or max_lines <= 1:
        return [text[:max_w]]

    tokens = [tok.strip() for tok in re.split(r"\s{2,}", text) if tok.strip()]
    if len(tokens) <= 1:
        return [text[:max_w]]

    def _pack(sep: str) -> List[str]:
        lines: List[str] = []
        current = ""
        for tok in tokens:
            candidate = f"{current}{sep}{tok}" if current else tok
            if len(candidate) <= max_w:
                current = candidate
            else:
                if current:
                    lines.append(current)
                current = tok
        if current:
            lines.append(current)
        return lines

    packed = _pack("  ")
    if len(packed) > max_lines:
        packed = _pack(" ")
    return [line[:max_w] for line in packed[:max_lines]]


def init_colors():
    curses.start_color()
    curses.use_default_colors()

    # Define color pairs if terminal supports colors
    if curses.has_colors():
        # Pair 1: Title / Accent (Cyan)
        curses.init_pair(1, curses.COLOR_CYAN, -1)
        # Pair 2: Selected item (White on Blue)
        curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_BLUE)
        # Pair 3: Highlight / Category (Yellow)
        curses.init_pair(3, curses.COLOR_YELLOW, -1)
        # Pair 4: Code / Command string (Green)
        curses.init_pair(4, curses.COLOR_GREEN, -1)
        # Pair 5: Footer / Status bar (Black on Cyan)
        curses.init_pair(5, curses.COLOR_BLACK, curses.COLOR_CYAN)
        # Pair 6: Warning / Error (Red)
        curses.init_pair(6, curses.COLOR_RED, -1)
        # Pair 7: Help / Key (Magenta)
        curses.init_pair(7, curses.COLOR_MAGENTA, -1)
        # Pair 8: Border (Blue)
        curses.init_pair(8, curses.COLOR_BLUE, -1)
        # Pair 9: Shadow (Dark Dim)
        curses.init_pair(9, curses.COLOR_BLACK, -1)


def draw_modal_shadow(stdscr, y: int, x: int, h: int, w: int):
    """Draws a visible 3D drop-shadow effect on stdscr behind/around a modal dialog."""
    max_y, max_x = stdscr.getmaxyx()
    shadow_attr = curses.color_pair(9) | curses.A_DIM
    shadow_char = "░"

    # Right side shadow (2 columns wide)
    for ry in range(y + 1, min(max_y, y + h + 1)):
        for rx in (x + w, x + w + 1):
            if 0 <= ry < max_y and 0 <= rx < max_x:
                try:
                    safe_addstr(stdscr, ry, rx, shadow_char, shadow_attr)
                except curses.error:
                    pass

    # Bottom shadow (1 row high)
    by = y + h
    if 0 <= by < max_y:
        for bx in range(x + 2, min(max_x, x + w + 2)):
            try:
                safe_addstr(stdscr, by, bx, shadow_char, shadow_attr)
            except curses.error:
                pass
    stdscr.refresh()


def draw_box(stdscr, y: int, x: int, h: int, w: int, title: str = "", color_pair: int = 8, is_modal: bool = False):
    """Draws a box with optional title border. Uses double-line UTF-8 borders for modals."""
    if h <= 1 or w <= 2:
        return
    attr = curses.color_pair(color_pair) | curses.A_BOLD if is_modal else curses.color_pair(color_pair)

    if is_modal:
        ul, ur, ll, lr = "╔", "╗", "╚", "╝"
        hl, vl = "═", "║"
        try:
            safe_addstr(stdscr, y, x, ul + hl * (w - 2) + ur, attr)
            for i in range(1, h - 1):
                safe_addstr(stdscr, y + i, x, vl, attr)
                safe_addstr(stdscr, y + i, x + w - 1, vl, attr)
            safe_addstr(stdscr, y + h - 1, x, ll + hl * (w - 2) + lr, attr)

            if title:
                title_text = f" 💡 {title[:max(1, w - 10)]} "
                safe_addstr(stdscr, y, x + 3, title_text, attr | curses.A_REVERSE)
            return
        except (curses.error, UnicodeEncodeError):
            pass

    # Standard ACS box fallback
    try:
        stdscr.attron(attr)
        stdscr.addch(y, x, curses.ACS_ULCORNER)
        stdscr.addch(y, x + w - 1, curses.ACS_URCORNER)
        stdscr.addch(y + h - 1, x, curses.ACS_LLCORNER)
        stdscr.addch(y + h - 1, x + w - 1, curses.ACS_LRCORNER)

        for i in range(1, w - 1):
            stdscr.addch(y, x + i, curses.ACS_HLINE)
            stdscr.addch(y + h - 1, x + i, curses.ACS_HLINE)

        for i in range(1, h - 1):
            stdscr.addch(y + i, x, curses.ACS_VLINE)
            stdscr.addch(y + i, x + w - 1, curses.ACS_VLINE)

        if title:
            title_text = f" {title[:w - 4]} "
            stdscr.addstr(y, x + 2, title_text, attr | curses.A_BOLD)
        stdscr.attroff(attr)
    except curses.error:
        pass


def safe_addstr(stdscr, y: int, x: int, text: str, attr: int = 0, max_w: int = -1):
    """Safely adds a string to curses window within bounds."""
    max_y, max_x = stdscr.getmaxyx()
    if y < 0 or y >= max_y or x < 0 or x >= max_x:
        return

    available_width = max_x - x
    if max_w > 0:
        available_width = min(available_width, max_w)

    if available_width <= 0:
        return

    clipped_text = text[:available_width]
    try:
        stdscr.addstr(y, x, clipped_text, attr)
    except curses.error:
        if len(clipped_text) > 1:
            try:
                stdscr.addstr(y, x, clipped_text[:-1], attr)
            except curses.error:
                pass


def prompt_input(stdscr, title: str, prompt_text: str, default_val: str = "") -> Optional[str]:
    """
    Renders a modal popup dialog to prompt user for single line input.
    Enables visible terminal cursor during editing and handles horizontal scrolling without flickering.
    """
    try:
        curses.curs_set(1)  # Enable visible cursor
    except curses.error:
        pass

    max_y, max_x = stdscr.getmaxyx()
    box_h = 7
    box_w = min(74, max_x - 4)
    box_y = max(1, (max_y - box_h) // 2)
    box_x = max(1, (max_x - box_w) // 2)

    win = curses.newwin(box_h, box_w, box_y, box_x)
    win.keypad(True)

    input_val = list(default_val)
    cursor_pos = len(input_val)
    view_offset = 0
    input_w = box_w - 6

    # Draw modal drop-shadow and static box frame ONCE to avoid flickering
    draw_modal_shadow(stdscr, box_y, box_x, box_h, box_w)
    win.erase()
    draw_box(win, 0, 0, box_h, box_w, title, 3, is_modal=True)
    safe_addstr(win, 2, 2, prompt_text, curses.color_pair(3) | curses.A_BOLD, box_w - 4)
    safe_addstr(win, 5, 2, t("modal_input_hint"), curses.color_pair(7), box_w - 4)

    try:
        while True:
            # Adjust horizontal scroll view offset to keep cursor visible
            if cursor_pos - view_offset >= input_w:
                view_offset = cursor_pos - input_w + 1
            elif cursor_pos < view_offset:
                view_offset = cursor_pos

            visible_chars = input_val[view_offset : view_offset + input_w]
            display_str = "".join(visible_chars)

            # Redraw ONLY the input field text line (no screen clear = zero flicker)
            padded_text = display_str.ljust(input_w)
            safe_addstr(win, 4, 2, "[", curses.color_pair(8))
            safe_addstr(win, 4, 3, padded_text, curses.A_BOLD, input_w)
            safe_addstr(win, 4, 3 + input_w, "]", curses.color_pair(8))

            # Position hardware cursor
            win.move(4, 3 + (cursor_pos - view_offset))
            win.refresh()

            key = win.getch()
            if key in (27,):  # ESC
                return None
            elif key in (10, 13, curses.KEY_ENTER):  # ENTER
                return "".join(input_val)
            elif key in (curses.KEY_BACKSPACE, 127, 8):
                if cursor_pos > 0:
                    input_val.pop(cursor_pos - 1)
                    cursor_pos -= 1
            elif key == curses.KEY_DC:  # DELETE key
                if cursor_pos < len(input_val):
                    input_val.pop(cursor_pos)
            elif key == curses.KEY_LEFT:
                if cursor_pos > 0:
                    cursor_pos -= 1
            elif key == curses.KEY_RIGHT:
                if cursor_pos < len(input_val):
                    cursor_pos += 1
            elif key == curses.KEY_HOME:
                cursor_pos = 0
            elif key == curses.KEY_END:
                cursor_pos = len(input_val)
            elif 32 <= key <= 126:
                input_val.insert(cursor_pos, chr(key))
                cursor_pos += 1
    finally:
        try:
            curses.curs_set(0)  # Hide cursor on dialog exit
        except curses.error:
            pass


def prompt_parameter_values(stdscr, cmd_data: Dict[str, Any]) -> Optional[str]:
    """
    Displays a modal dialog to fill parameters for a command template.
    Returns the compiled command string or None if cancelled.
    """
    raw_cmd = cmd_data.get("command", "")
    placeholders = extract_placeholders(raw_cmd)
    if not placeholders:
        return raw_cmd

    params_info = {p.get("name"): p for p in cmd_data.get("params", [])}

    # Store user values for each placeholder
    values = {}
    for p in placeholders:
        default_val = params_info.get(p, {}).get("default", "")
        values[p] = default_val

    # Single-parameter shortcut: direct prompt dialog without double-modal overlay
    if len(placeholders) == 1:
        p_curr = placeholders[0]
        p_meta = params_info.get(p_curr, {})
        p_desc = localize_param_description(p_curr, p_meta.get("description"))
        new_val = prompt_input(stdscr, t("modal_param_single_title", name=p_curr), p_desc, values[p_curr])
        if new_val is None:
            return None
        return raw_cmd.replace(f"{{{p_curr}}}", new_val)

    # Multi-parameter dialog loop
    current_idx = 0

    while True:
        max_y, max_x = stdscr.getmaxyx()
        box_h = min(max_y - 2, max(12, len(placeholders) * 3 + 7))
        box_w = min(76, max_x - 4)
        box_y = max(1, (max_y - box_h) // 2)
        box_x = max(1, (max_x - box_w) // 2)

        stdscr.touchwin()
        draw_modal_shadow(stdscr, box_y, box_x, box_h, box_w)

        win = curses.newwin(box_h, box_w, box_y, box_x)
        win.keypad(True)
        win.erase()

        draw_box(
            win,
            0,
            0,
            box_h,
            box_w,
            t("modal_params_title", title=cmd_data.get("title", "")[:30]),
            3,
            is_modal=True,
        )

        safe_addstr(win, 1, 2, t("modal_params_prompt"), curses.color_pair(3), box_w - 4)

        # Draw parameter input fields
        start_y = 3
        val_inner_w = max(1, box_w - 6)
        for i, p_name in enumerate(placeholders):
            if start_y + i * 2 + 1 >= box_h - 3:
                break

            p_meta = params_info.get(p_name, {})
            p_desc = localize_param_description(p_name, p_meta.get("description"))
            is_active = (i == current_idx)

            field_attr = curses.color_pair(2) if is_active else curses.A_NORMAL
            label_attr = curses.color_pair(1) | curses.A_BOLD if is_active else curses.color_pair(3)

            label = f"{{{p_name}}}: {p_desc}"
            safe_addstr(win, start_y + i * 2, 2, label, label_attr, box_w - 4)

            val_str = values[p_name]
            if len(val_str) > val_inner_w and val_inner_w > 1:
                display_val = val_str[:val_inner_w - 1] + "…"
            else:
                display_val = val_str[:val_inner_w]
            val_box = f"[{display_val:<{val_inner_w}}]"
            safe_addstr(win, start_y + i * 2 + 1, 2, val_box, field_attr, box_w - 4)

        # Show current preview of compiled command
        preview_cmd = raw_cmd
        for k, v in values.items():
            preview_cmd = preview_cmd.replace(f"{{{k}}}", v)

        prev_y = box_h - 3
        prev_label = t("modal_preview_label")
        safe_addstr(win, prev_y, 2, prev_label, curses.color_pair(3) | curses.A_BOLD)
        safe_addstr(
            win,
            prev_y,
            2 + len(prev_label),
            preview_cmd,
            curses.color_pair(4) | curses.A_BOLD,
            max(1, box_w - 4 - len(prev_label)),
        )

        shortcuts = t("modal_params_hint")
        safe_addstr(win, box_h - 2, 2, shortcuts, curses.color_pair(7), box_w - 4)
        win.refresh()

        key = win.getch()

        if key in (27,):  # ESC
            return None
        elif key in (curses.KEY_UP, 107):  # UP or 'k'
            current_idx = (current_idx - 1) % len(placeholders)
        elif key in (curses.KEY_DOWN, 106, 9):  # DOWN or 'j' or TAB
            current_idx = (current_idx + 1) % len(placeholders)
        elif key in (ord('c'), ord('C')):  # Explicit confirm & execute
            return preview_cmd
        elif key in (10, 13, curses.KEY_ENTER):  # ENTER on field -> edit
            p_curr = placeholders[current_idx]
            p_meta = params_info.get(p_curr, {})
            p_desc = localize_param_description(p_curr, p_meta.get("description"))

            new_val = prompt_input(stdscr, t("modal_param_single_title", name=p_curr), p_desc, values[p_curr])
            if new_val is not None:
                values[p_curr] = new_val
                # Recalculate preview_cmd immediately with updated values
                preview_cmd = raw_cmd
                for k, v in values.items():
                    preview_cmd = preview_cmd.replace(f"{{{k}}}", v)

                if current_idx < len(placeholders) - 1:
                    current_idx += 1
                else:
                    return preview_cmd
        elif key in (ord('e'), ord('E')):
            # Raw edit preview command
            raw_edited = prompt_input(
                stdscr,
                t("modal_raw_edit_title"),
                t("modal_raw_edit_prompt"),
                preview_cmd,
            )
            if raw_edited is not None:
                return raw_edited


def prompt_configure_params(
    stdscr,
    cmd_str: str,
    existing_params: Optional[List[Dict[str, str]]] = None
) -> Optional[List[Dict[str, str]]]:
    """
    Modal dialog to configure default values and optional descriptions for
    placeholders extracted from cmd_str.
    Returns the configured params list, or None if cancelled.
    """
    placeholders = extract_placeholders(cmd_str)
    if not placeholders:
        return []

    existing_map = {
        p.get("name"): p
        for p in (existing_params or [])
        if isinstance(p, dict) and p.get("name")
    }

    params: List[Dict[str, str]] = []
    for p_name in placeholders:
        meta = existing_map.get(p_name, {})
        params.append({
            "name": p_name,
            "default": meta.get("default", ""),
            "description": localize_param_description(p_name, meta.get("description")),
        })

    current_idx = 0
    scroll_offset = 0

    while True:
        max_y, max_x = stdscr.getmaxyx()
        box_h = min(max_y - 2, max(10, len(params) * 2 + 6))
        box_w = min(76, max_x - 4)
        box_y = max(1, (max_y - box_h) // 2)
        box_x = max(1, (max_x - box_w) // 2)

        stdscr.touchwin()
        draw_modal_shadow(stdscr, box_y, box_x, box_h, box_w)

        win = curses.newwin(box_h, box_w, box_y, box_x)
        win.keypad(True)
        win.erase()

        modal_title = t("modal_cfg_params_title", curr=current_idx + 1, total=len(params))
        draw_box(win, 0, 0, box_h, box_w, modal_title, 3, is_modal=True)

        cmd_label = t("modal_cfg_cmd_label")
        safe_addstr(win, 1, 2, cmd_label, curses.color_pair(3) | curses.A_BOLD)
        safe_addstr(win, 1, 2 + len(cmd_label), cmd_str, curses.color_pair(4), max(1, box_w - 4 - len(cmd_label)))

        start_y = 3
        max_visible = max(1, (box_h - 6) // 2)
        if current_idx < scroll_offset:
            scroll_offset = current_idx
        elif current_idx >= scroll_offset + max_visible:
            scroll_offset = current_idx - max_visible + 1

        def_prefix = t("modal_cfg_default_prefix")
        val_width = max(1, (box_w - 4) - len(def_prefix) - 1)
        for visible_i in range(max_visible):
            p_idx = scroll_offset + visible_i
            if p_idx >= len(params):
                break

            param = params[p_idx]
            p_name = param["name"]
            p_desc = param["description"]
            p_default = param["default"]
            is_active = (p_idx == current_idx)

            label_attr = curses.color_pair(1) | curses.A_BOLD if is_active else curses.color_pair(3)
            field_attr = curses.color_pair(2) if is_active else curses.A_NORMAL
            prefix = "> " if is_active else "  "

            row_y = start_y + visible_i * 2
            label = f"{prefix}{{{p_name}}}: {p_desc}"
            safe_addstr(win, row_y, 2, label, label_attr, box_w - 4)

            if len(p_default) > val_width and val_width > 1:
                display_def = p_default[:val_width - 1] + "…"
            else:
                display_def = p_default[:val_width]
            val_box = f"{def_prefix}{display_def:<{val_width}}]"
            safe_addstr(win, row_y + 1, 2, val_box, field_attr, box_w - 4)

        # Live preview with configured defaults applied
        preview_cmd = cmd_str
        for p in params:
            if p["default"]:
                preview_cmd = preview_cmd.replace(f"{{{p['name']}}}", p["default"])

        prev_y = box_h - 3
        prev_label = t("modal_preview_label")
        safe_addstr(win, prev_y, 2, prev_label, curses.color_pair(3) | curses.A_BOLD)
        safe_addstr(
            win,
            prev_y,
            2 + len(prev_label),
            preview_cmd,
            curses.color_pair(4) | curses.A_BOLD,
            max(1, box_w - 4 - len(prev_label)),
        )

        shortcuts = t("modal_cfg_hint")
        safe_addstr(win, box_h - 2, 2, shortcuts, curses.color_pair(7), box_w - 4)
        win.refresh()

        key = win.getch()

        if key in (27,):  # ESC
            return None
        elif key in (curses.KEY_UP, ord('k')):
            current_idx = (current_idx - 1) % len(params)
        elif key in (curses.KEY_DOWN, ord('j'), 9):  # DOWN, j, TAB
            current_idx = (current_idx + 1) % len(params)
        elif key in (ord('s'), ord('S'), ord('c'), ord('C')):  # Save & confirm
            return params
        elif key in (10, 13, curses.KEY_ENTER):  # Edit default value
            curr = params[current_idx]
            new_default = prompt_input(
                stdscr,
                t("modal_cfg_def_title", name=curr["name"]),
                t("modal_cfg_def_prompt", name=curr["name"]),
                curr["default"],
            )
            if new_default is not None:
                curr["default"] = new_default
        elif key in (ord('d'), ord('D')):  # Edit description
            curr = params[current_idx]
            new_desc = prompt_input(
                stdscr,
                t("modal_cfg_desc_title", name=curr["name"]),
                t("modal_cfg_desc_prompt", name=curr["name"]),
                curr["description"],
            )
            if new_desc is not None:
                curr["description"] = new_desc.strip() or t("param_default_desc", name=curr["name"])


def prompt_add_edit_command(
    stdscr,
    db: CommandDatabase,
    existing_cmd: Optional[Dict[str, Any]] = None,
    default_category: str = "Custom",
) -> bool:
    """
    Modal dialog to add a new custom command or edit an existing command.
    If the command contains {placeholder} parameters, opens a guided modal
    to configure default values and optional descriptions.
    """
    is_edit = existing_cmd is not None
    title_modal = t("modal_edit_cmd_title") if is_edit else t("modal_add_cmd_title")

    title_val = existing_cmd.get("title", "") if is_edit else ""
    cat_val = existing_cmd.get("category", "Custom") if is_edit else (default_category or "Custom")
    cmd_val = existing_cmd.get("command", "") if is_edit else ""
    desc_val = existing_cmd.get("description", "") if is_edit else ""
    tags_val = ", ".join(existing_cmd.get("tags", [])) if is_edit else ""

    # Prompt step by step
    t_val = prompt_input(stdscr, title_modal, t("modal_step1_title"), title_val)
    if t_val is None or not t_val.strip():
        return False

    c = prompt_input(stdscr, title_modal, t("modal_step2_cat"), cat_val)
    if c is None:
        return False
    if not c.strip():
        c = "Custom"

    cmd_str = prompt_input(stdscr, title_modal, t("modal_step3_cmd"), cmd_val)
    if cmd_str is None or not cmd_str.strip():
        return False

    d = prompt_input(stdscr, title_modal, t("modal_step4_desc"), desc_val)
    if d is None:
        return False

    tg = prompt_input(stdscr, title_modal, t("modal_step5_tags"), tags_val)
    if tg is None:
        return False
    tags_list = [x.strip() for x in tg.split(",") if x.strip()]

    # Step 6: configure placeholder defaults and optional descriptions if present
    clean_cmd = cmd_str.strip()
    placeholders = extract_placeholders(clean_cmd)
    params_list: List[Dict[str, str]] = []
    if placeholders:
        existing_params = existing_cmd.get("params", []) if is_edit else None
        configured = prompt_configure_params(stdscr, clean_cmd, existing_params=existing_params)
        if configured is None:
            return False
        params_list = configured

    if is_edit:
        db.update_command(existing_cmd["id"], {
            "title": t_val.strip(),
            "category": c.strip(),
            "command": clean_cmd,
            "description": d.strip(),
            "tags": tags_list,
            "params": params_list,
        })
    else:
        db.add_command(
            title=t_val.strip(),
            category=c.strip(),
            command_str=clean_cmd,
            description=d.strip(),
            tags=tags_list,
            params=params_list,
        )
    return True


def prompt_select_language(stdscr, current_lang: str) -> Optional[str]:
    """
    Displays a modal picker to choose the interface language from SUPPORTED_LANGUAGES.
    Returns the chosen language code, or None if cancelled.
    """
    try:
        current_idx = SUPPORTED_LANGUAGES.index(current_lang)
    except ValueError:
        current_idx = 0
    scroll_offset = 0

    while True:
        max_y, max_x = stdscr.getmaxyx()
        box_h = min(max_y - 2, len(SUPPORTED_LANGUAGES) + 6)
        box_w = min(56, max_x - 4)
        box_y = max(1, (max_y - box_h) // 2)
        box_x = max(1, (max_x - box_w) // 2)

        stdscr.touchwin()
        draw_modal_shadow(stdscr, box_y, box_x, box_h, box_w)

        win = curses.newwin(box_h, box_w, box_y, box_x)
        win.keypad(True)
        win.erase()

        draw_box(win, 0, 0, box_h, box_w, t("modal_lang_title"), 3, is_modal=True)
        safe_addstr(win, 1, 2, t("modal_lang_prompt"), curses.color_pair(3), box_w - 4)

        start_y = 3
        max_visible = max(1, box_h - 5)
        if current_idx < scroll_offset:
            scroll_offset = current_idx
        elif current_idx >= scroll_offset + max_visible:
            scroll_offset = current_idx - max_visible + 1

        for visible_i in range(max_visible):
            idx = scroll_offset + visible_i
            if idx >= len(SUPPORTED_LANGUAGES):
                break
            code = SUPPORTED_LANGUAGES[idx]
            name = LANGUAGE_NAMES.get(code, code.upper())
            is_selected = (idx == current_idx)
            active_mark = " *" if code == current_lang else ""
            prefix = "> " if is_selected else "  "
            attr = curses.color_pair(2) if is_selected else curses.A_NORMAL
            line = f"{prefix}[{code.upper()}] {name}{active_mark}"
            safe_addstr(win, start_y + visible_i, 2, line.ljust(max(1, box_w - 4)), attr, box_w - 4)

        safe_addstr(win, box_h - 2, 2, t("modal_lang_hint"), curses.color_pair(7), box_w - 4)
        win.refresh()

        key = win.getch()
        if key in (27,):  # ESC
            return None
        elif key in (curses.KEY_UP, ord('k')):
            current_idx = (current_idx - 1) % len(SUPPORTED_LANGUAGES)
        elif key in (curses.KEY_DOWN, ord('j'), 9):
            current_idx = (current_idx + 1) % len(SUPPORTED_LANGUAGES)
        elif key in (10, 13, curses.KEY_ENTER):
            return SUPPORTED_LANGUAGES[current_idx]


def show_help_modal(stdscr):
    """Displays a scrollable help modal window with author credits pinned at the bottom."""
    scroll_offset = 0
    while True:
        max_y, max_x = stdscr.getmaxyx()
        box_h = min(max_y - 2, 29)
        box_w = min(78, max_x - 4)
        box_y = max(1, (max_y - box_h) // 2)
        box_x = max(1, (max_x - box_w) // 2)

        draw_modal_shadow(stdscr, box_y, box_x, box_h, box_w)
        win = curses.newwin(box_h, box_w, box_y, box_x)
        win.keypad(True)
        win.erase()

        draw_box(win, 0, 0, box_h, box_w, t("help_title"), 3, is_modal=True)

        help_lines = [
            (t("help_nav_section"), curses.color_pair(3) | curses.A_BOLD),
            (t("help_nav_move"), curses.A_NORMAL),
            (t("help_nav_tab"), curses.A_NORMAL),
            (t("help_nav_search"), curses.A_NORMAL),
            (t("help_nav_esc"), curses.A_NORMAL),
            ("", curses.A_NORMAL),
            (t("help_actions_section"), curses.color_pair(3) | curses.A_BOLD),
            (t("help_act_enter"), curses.A_NORMAL),
            (t("help_act_e"), curses.A_NORMAL),
            (t("help_act_a"), curses.A_NORMAL),
            (t("help_act_m"), curses.A_NORMAL),
            (t("help_act_y"), curses.A_NORMAL),
            (t("help_act_d"), curses.A_NORMAL),
            (t("help_act_space"), curses.A_NORMAL),
            (t("help_act_l"), curses.A_NORMAL),
            (t("help_act_c"), curses.A_NORMAL),
            (t("help_act_help"), curses.A_NORMAL),
            (t("help_act_q"), curses.A_NORMAL),
            ("", curses.A_NORMAL),
            (t("help_ph_section"), curses.color_pair(3) | curses.A_BOLD),
            (t("help_ph_1"), curses.A_NORMAL),
            (t("help_ph_2"), curses.A_NORMAL),
        ]

        inner_w = max(1, box_w - 4)
        max_visible = max(1, box_h - 5)
        max_scroll = max(0, len(help_lines) - max_visible)
        scroll_offset = max(0, min(scroll_offset, max_scroll))

        for idx in range(max_visible):
            line_idx = scroll_offset + idx
            if line_idx >= len(help_lines):
                break
            line_text, attr = help_lines[line_idx]
            safe_addstr(win, idx + 2, 2, line_text, attr, inner_w)

        if box_h >= 6:
            credit_text = get_help_credits()[:inner_w]
            credit_x = 2 + max(0, (inner_w - len(credit_text)) // 2)
            safe_addstr(
                win,
                box_h - 3,
                credit_x,
                credit_text,
                curses.color_pair(1) | curses.A_BOLD,
                max(1, box_w - 2 - credit_x),
            )

        safe_addstr(win, box_h - 2, 2, t("help_footer"), curses.color_pair(7), inner_w)
        win.refresh()

        key = win.getch()
        if key in (curses.KEY_UP, ord('k')):
            if scroll_offset > 0:
                scroll_offset -= 1
        elif key in (curses.KEY_DOWN, ord('j')):
            if scroll_offset < max_scroll:
                scroll_offset += 1
        elif key:
            break


class CmdHelperTUI:
    def __init__(self, stdscr, language: Optional[str] = None):
        self.stdscr = stdscr
        self.hostname: str = get_short_hostname()
        self.db = CommandDatabase(language=language) if language is not None else CommandDatabase()

        # UI State
        self.categories = self.db.get_categories()
        self.selected_cat_idx = 0
        self.selected_cmd_idx = 0
        self.active_panel = "commands"  # "categories" or "commands"

        self.query = ""
        self.search_mode = False

        # Reorder state
        self.reorder_mode = False
        self.reorder_target: Optional[str] = None  # "commands" or "categories"
        self._reorder_backup_commands: Optional[List[Dict[str, Any]]] = None
        self._reorder_backup_category_order: Optional[List[str]] = None
        self._reorder_orig_categories: Optional[List[str]] = None
        self._reorder_orig_idx: int = 0

        self.status_msg = t("status_welcome")

    def get_current_category(self) -> str:
        if 0 <= self.selected_cat_idx < len(self.categories):
            return self.categories[self.selected_cat_idx]
        return self.categories[0] if self.categories else "Custom"

    def get_filtered_commands(self) -> List[Dict[str, Any]]:
        cat = self.get_current_category()
        return self.db.filter(category=cat, query=self.query)

    def _apply_language(self, new_lang: str) -> str:
        """Applies and persists new_lang while keeping the active category selection intact."""
        prev_cat = self.get_current_category()
        was_all = is_all_commands_category(prev_cat)
        self.db.set_language(new_lang, save=True)
        self.categories = self.db.get_categories()
        if was_all:
            new_all = get_all_commands_label(new_lang)
            if new_all in self.categories:
                self.selected_cat_idx = self.categories.index(new_all)
        elif prev_cat in self.categories:
            self.selected_cat_idx = self.categories.index(prev_cat)
        self.status_msg = t("status_lang_changed")
        return new_lang

    def handle_select_language(self) -> Optional[str]:
        """Opens the language picker modal and applies the selected language."""
        current = self.db.get_language()
        chosen = prompt_select_language(self.stdscr, current)
        if not chosen:
            return None
        return self._apply_language(chosen)

    def handle_toggle_language(self) -> str:
        """Cycles interface language through SUPPORTED_LANGUAGES and persists it."""
        curr = self.db.get_language()
        try:
            idx = SUPPORTED_LANGUAGES.index(curr)
        except ValueError:
            idx = 0
        new_lang = SUPPORTED_LANGUAGES[(idx + 1) % len(SUPPORTED_LANGUAGES)]
        return self._apply_language(new_lang)

    def run(self):
        init_colors()
        curses.curs_set(0)
        self.stdscr.keypad(True)

        while True:
            self.categories = self.db.get_categories()
            # Ensure indices stay in bounds
            if self.selected_cat_idx >= len(self.categories):
                self.selected_cat_idx = max(0, len(self.categories) - 1)

            filtered_cmds = self.get_filtered_commands()
            if self.selected_cmd_idx >= len(filtered_cmds):
                self.selected_cmd_idx = max(0, len(filtered_cmds) - 1)

            self.draw_ui(filtered_cmds)

            key = self.stdscr.getch()

            if self.search_mode:
                self.handle_search_input(key)
                continue

            if self.reorder_mode:
                self.handle_reorder_input(key, filtered_cmds)
                continue

            if key in (ord('q'), ord('Q')):
                break
            elif key in (ord('?'), ord('h'), ord('H')):
                show_help_modal(self.stdscr)
            elif key in (ord('l'), ord('L')):
                self.handle_select_language()
            elif key in (ord('/'), ord('s'), ord('S')):
                self.search_mode = True
                self.status_msg = t("status_search_active")
            elif key in (9, curses.KEY_LEFT, curses.KEY_RIGHT):  # TAB or Left/Right
                self.active_panel = "categories" if self.active_panel == "commands" else "commands"
            elif key == curses.KEY_UP or key == ord('k'):
                if self.active_panel == "categories":
                    if self.selected_cat_idx > 0:
                        self.selected_cat_idx -= 1
                        self.selected_cmd_idx = 0
                else:
                    if self.selected_cmd_idx > 0:
                        self.selected_cmd_idx -= 1
            elif key == curses.KEY_DOWN or key == ord('j'):
                if self.active_panel == "categories":
                    if self.selected_cat_idx < len(self.categories) - 1:
                        self.selected_cat_idx += 1
                        self.selected_cmd_idx = 0
                else:
                    if self.selected_cmd_idx < len(filtered_cmds) - 1:
                        self.selected_cmd_idx += 1
            elif key == curses.KEY_PPAGE:  # PAGE UP
                self.selected_cmd_idx = max(0, self.selected_cmd_idx - 8)
            elif key == curses.KEY_NPAGE:  # PAGE DOWN
                self.selected_cmd_idx = min(len(filtered_cmds) - 1, self.selected_cmd_idx + 8) if filtered_cmds else 0
            elif key in (10, 13, curses.KEY_ENTER):  # ENTER -> execute/fill params
                if filtered_cmds and 0 <= self.selected_cmd_idx < len(filtered_cmds):
                    cmd_data = filtered_cmds[self.selected_cmd_idx]
                    compiled_cmd = prompt_parameter_values(self.stdscr, cmd_data)
                    if compiled_cmd:
                        run_command_in_terminal(self.stdscr, compiled_cmd)
                        self.status_msg = t("status_executed", cmd=compiled_cmd[:40])
            elif key == ord(' '):  # Start reorder mode
                self.start_reorder_mode(filtered_cmds)
            elif key in (ord('e'), ord('E')):  # Fast edit before execute
                if filtered_cmds and 0 <= self.selected_cmd_idx < len(filtered_cmds):
                    cmd_data = filtered_cmds[self.selected_cmd_idx]
                    raw = prompt_input(
                        self.stdscr,
                        t("modal_fast_edit_title"),
                        t("modal_fast_edit_prompt"),
                        cmd_data.get("command", ""),
                    )
                    if raw:
                        run_command_in_terminal(self.stdscr, raw)
                        self.status_msg = t("status_executed", cmd=raw[:40])
            elif key in (ord('a'), ord('A')):  # Add category or custom command
                if self.active_panel == "categories":
                    self.handle_add_category()
                else:
                    curr_cat = self.get_current_category()
                    default_cat = "Custom" if is_all_commands_category(curr_cat) else curr_cat
                    if prompt_add_edit_command(self.stdscr, self.db, default_category=default_cat):
                        self.status_msg = t("status_cmd_added")
            elif key in (ord('m'), ord('M')):  # Rename category or edit existing command
                if self.active_panel == "categories":
                    self.handle_rename_category()
                elif filtered_cmds and 0 <= self.selected_cmd_idx < len(filtered_cmds):
                    cmd_data = filtered_cmds[self.selected_cmd_idx]
                    if prompt_add_edit_command(self.stdscr, self.db, existing_cmd=cmd_data):
                        self.status_msg = t("status_cmd_updated")
            elif key in (ord('y'), ord('Y')):  # Clone selected command
                self.handle_clone_command(filtered_cmds)
            elif key in (ord('d'), ord('D'), curses.KEY_DC):  # Delete category or command
                if self.active_panel == "categories":
                    self.handle_delete_category()
                elif filtered_cmds and 0 <= self.selected_cmd_idx < len(filtered_cmds):
                    cmd_data = filtered_cmds[self.selected_cmd_idx]
                    confirm = prompt_input(
                        self.stdscr,
                        t("modal_del_cmd_title"),
                        t("modal_del_cmd_prompt", title=cmd_data.get("title", "")[:32]),
                        ""
                    )
                    if confirm and confirm.lower().strip() in (
                        "si", "sì", "sí", "yes", "y", "oui", "o", "sim", "ja", "j"
                    ):
                        self.db.delete_command(cmd_data["id"])
                        self.status_msg = t("status_cmd_deleted")
            elif key in (ord('c'), ord('C')):  # Open config file in nano
                config_path = str(self.db.file_path)
                curses.endwin()
                os.system(f'nano "{config_path}"')
                # Reinitialise curses and reload DB after editing
                self.stdscr = curses.initscr()
                self.stdscr.keypad(True)
                init_colors()
                curses.curs_set(0)
                self.db.load()
                self.categories = self.db.get_categories()
                self.selected_cmd_idx = 0
                self.status_msg = t("status_config_reloaded", path=config_path)

    def handle_clone_command(self, filtered_cmds: List[Dict[str, Any]]) -> bool:
        if self.active_panel != "commands":
            self.status_msg = t("status_clone_select_cmd_panel")
            return False
        if not filtered_cmds or not (0 <= self.selected_cmd_idx < len(filtered_cmds)):
            return False

        cmd_data = filtered_cmds[self.selected_cmd_idx]
        cloned = self.db.clone_command(cmd_data.get("id", ""), cmd_ref=cmd_data)
        if not cloned:
            return False

        new_filtered = self.get_filtered_commands()
        for idx, item in enumerate(new_filtered):
            if item is cloned:
                self.selected_cmd_idx = idx
                break

        self.status_msg = t("status_cmd_cloned", title=cloned.get("title", "")[:32])
        return True

    def handle_add_category(self) -> bool:
        name = prompt_input(
            self.stdscr,
            t("modal_add_cat_title"),
            t("modal_add_cat_prompt"),
            "",
        )
        if name is None:
            return False
        clean = name.strip()
        if not clean:
            self.status_msg = t("status_cat_invalid")
            return False
        if not self.db.add_category(clean):
            self.status_msg = t("status_cat_exists", name=clean)
            return False

        self.categories = self.db.get_categories()
        if clean in self.categories:
            self.selected_cat_idx = self.categories.index(clean)
            self.selected_cmd_idx = 0
        self.status_msg = t("status_cat_created", name=clean)
        return True

    def handle_rename_category(self) -> bool:
        if not (0 <= self.selected_cat_idx < len(self.categories)):
            return False
        old_name = self.categories[self.selected_cat_idx]
        if is_protected_category(old_name):
            self.status_msg = t("status_cat_protected_rename", name=old_name)
            return False

        new_name = prompt_input(
            self.stdscr,
            t("modal_rename_cat_title"),
            t("modal_rename_cat_prompt", name=old_name[:40]),
            old_name,
        )
        if new_name is None:
            return False
        clean_new = new_name.strip()
        if not clean_new or clean_new == old_name:
            return False
        if not self.db.rename_category(old_name, clean_new):
            self.status_msg = t("status_cat_rename_exists", name=clean_new)
            return False

        self.categories = self.db.get_categories()
        if clean_new in self.categories:
            self.selected_cat_idx = self.categories.index(clean_new)
        self.status_msg = t("status_cat_renamed", name=clean_new)
        return True

    def handle_delete_category(self) -> bool:
        if not (0 <= self.selected_cat_idx < len(self.categories)):
            return False
        cat_name = self.categories[self.selected_cat_idx]
        if is_protected_category(cat_name):
            self.status_msg = t("status_cat_protected_delete", name=cat_name)
            return False

        cat_cmds = self.db.filter(category=cat_name)
        count = len(cat_cmds)
        label_cmds = t("count_one_cmd") if count == 1 else t("count_many_cmds", count=count)
        if count == 0:
            confirm = prompt_input(
                self.stdscr,
                t("modal_del_cat_title", name=cat_name[:35]),
                t("modal_del_cat_empty_prompt"),
                "",
            )
            if not confirm or confirm.lower().strip() not in (
                "si", "sì", "sí", "yes", "y", "oui", "o", "sim", "ja", "j"
            ):
                self.status_msg = t("status_cat_del_cancelled")
                return False
            delete_cmds = False
        else:
            confirm = prompt_input(
                self.stdscr,
                t("modal_del_cat_title", name=cat_name[:35]),
                t("modal_del_cat_nonempty_prompt", label_cmds=label_cmds),
                "",
            )
            ans = (confirm or "").lower().strip()
            if ans in ("sposta", "move", "custom", "deplacer", "déplacer", "mover", "verschieben"):
                delete_cmds = False
            elif ans in (
                "elimina", "delete", "tutto", "all",
                "supprimer", "tout", "eliminar", "todo",
                "apagar", "tudo", "loschen", "löschen", "alles",
            ):
                delete_cmds = True
            else:
                self.status_msg = t("status_cat_del_cancelled")
                return False

        if not self.db.delete_category(cat_name, delete_commands=delete_cmds):
            return False

        self.categories = self.db.get_categories()
        if self.selected_cat_idx >= len(self.categories):
            self.selected_cat_idx = max(0, len(self.categories) - 1)
        self.selected_cmd_idx = 0

        if count == 0:
            self.status_msg = t("status_cat_deleted_empty", name=cat_name)
        elif delete_cmds:
            self.status_msg = t("status_cat_deleted_all", name=cat_name, label_cmds=label_cmds)
        else:
            self.status_msg = t("status_cat_deleted_moved", name=cat_name, label_cmds=label_cmds)
        return True

    def start_reorder_mode(self, filtered_cmds: List[Dict[str, Any]]) -> bool:
        if self.active_panel == "categories":
            if len(self.categories) < 2 or not (0 <= self.selected_cat_idx < len(self.categories)):
                self.status_msg = t("status_reorder_need_2_cats")
                return False

            self.reorder_mode = True
            self.reorder_target = "categories"
            self._reorder_backup_category_order = list(self.db.category_order)
            self._reorder_orig_categories = list(self.categories)
            self._reorder_orig_idx = self.selected_cat_idx
            cat_name = self.categories[self.selected_cat_idx]
            self.status_msg = t("status_reorder_cat_start", name=cat_name[:28])
            return True

        if self.query:
            self.status_msg = t("status_reorder_clear_search")
            return False
        if len(filtered_cmds) < 2 or not (0 <= self.selected_cmd_idx < len(filtered_cmds)):
            self.status_msg = t("status_reorder_need_2_cmds")
            return False

        self.reorder_mode = True
        self.reorder_target = "commands"
        self._reorder_backup_commands = list(self.db.commands)
        self._reorder_orig_idx = self.selected_cmd_idx
        title = filtered_cmds[self.selected_cmd_idx].get("title", "")
        self.status_msg = t("status_reorder_cmd_start", title=title[:30])
        return True

    def handle_reorder_input(self, key: int, filtered_cmds: List[Dict[str, Any]]) -> None:
        if self.reorder_target == "categories":
            if key == ord(' '):  # Fix category in new position and save
                changed = (self._reorder_orig_categories is None) or (self.categories != self._reorder_orig_categories)
                self.reorder_mode = False
                self.reorder_target = None
                if changed:
                    self.db.save()
                    self.status_msg = t("status_reorder_cat_saved")
                else:
                    if self._reorder_backup_category_order is not None:
                        self.db.category_order = self._reorder_backup_category_order
                    self.status_msg = t("status_reorder_unchanged")
                self._reorder_backup_category_order = None
                self._reorder_orig_categories = None
            elif key == 27:  # ESC -> cancel and restore original category order
                if self._reorder_backup_category_order is not None:
                    self.db.category_order = self._reorder_backup_category_order
                self.categories = self.db.get_categories()
                self.selected_cat_idx = self._reorder_orig_idx
                self.reorder_mode = False
                self.reorder_target = None
                self._reorder_backup_category_order = None
                self._reorder_orig_categories = None
                self.status_msg = t("status_reorder_cat_cancelled")
            elif key in (curses.KEY_UP, ord('k')):
                if 0 < self.selected_cat_idx < len(self.categories):
                    cat_name = self.categories[self.selected_cat_idx]
                    if self.db.move_category(cat_name, -1, save=False):
                        self.selected_cat_idx -= 1
                        self.categories = self.db.get_categories()
            elif key in (curses.KEY_DOWN, ord('j')):
                if 0 <= self.selected_cat_idx < len(self.categories) - 1:
                    cat_name = self.categories[self.selected_cat_idx]
                    if self.db.move_category(cat_name, 1, save=False):
                        self.selected_cat_idx += 1
                        self.categories = self.db.get_categories()
            return

        if key == ord(' '):  # Fix item in new position and save
            changed = (self._reorder_backup_commands is None) or (self.db.commands != self._reorder_backup_commands)
            self.reorder_mode = False
            self.reorder_target = None
            self._reorder_backup_commands = None
            if changed:
                self.db.save()
                self.status_msg = t("status_reorder_cmd_saved")
            else:
                self.status_msg = t("status_reorder_unchanged")
        elif key == 27:  # ESC -> cancel and restore original order
            if self._reorder_backup_commands is not None:
                self.db.commands = self._reorder_backup_commands
                self.selected_cmd_idx = self._reorder_orig_idx
            self.reorder_mode = False
            self.reorder_target = None
            self._reorder_backup_commands = None
            self.status_msg = t("status_reorder_cmd_cancelled")
        elif key in (curses.KEY_UP, ord('k')):
            if filtered_cmds and 0 < self.selected_cmd_idx < len(filtered_cmds):
                cmd_data = filtered_cmds[self.selected_cmd_idx]
                if self.db.move_command(
                    cmd_data.get("id", ""),
                    -1,
                    category=self.get_current_category(),
                    save=False,
                    cmd_ref=cmd_data,
                ):
                    self.selected_cmd_idx -= 1
        elif key in (curses.KEY_DOWN, ord('j')):
            if filtered_cmds and 0 <= self.selected_cmd_idx < len(filtered_cmds) - 1:
                cmd_data = filtered_cmds[self.selected_cmd_idx]
                if self.db.move_command(
                    cmd_data.get("id", ""),
                    1,
                    category=self.get_current_category(),
                    save=False,
                    cmd_ref=cmd_data,
                ):
                    self.selected_cmd_idx += 1

    def handle_search_input(self, key):
        if key == 27:  # ESC
            self.search_mode = False
            self.status_msg = t("status_search_done")
        elif key in (10, 13, curses.KEY_ENTER):
            self.search_mode = False
            self.active_panel = "commands"
            self.selected_cmd_idx = 0
            self.status_msg = t("status_search_applied", query=self.query)
        elif key in (curses.KEY_BACKSPACE, 127, 8):
            if len(self.query) > 0:
                self.query = self.query[:-1]
                self.selected_cmd_idx = 0
        elif 32 <= key <= 126:
            self.query += chr(key)
            self.selected_cmd_idx = 0

    def draw_ui(self, filtered_cmds: List[Dict[str, Any]]):
        self.stdscr.erase()
        max_y, max_x = self.stdscr.getmaxyx()

        if max_y < 12 or max_x < 50:
            safe_addstr(self.stdscr, 0, 0, t("tui_terminal_small"), curses.color_pair(6))
            self.stdscr.refresh()
            return

        # 1. Header Bar (Row 0)
        lang_code = self.db.get_language().upper()
        search_prefix = t("tui_search_active_prefix")
        search_status = t("tui_search_query", query=self.query) if self.query else t("tui_search_prompt")
        if self.search_mode:
            search_status = f"{search_prefix}{self.query}_]"

        max_header_w = max(1, max_x - len(search_status) - 3)
        display_host = self.hostname
        header_text = t("tui_header_title", version=__version__, host=display_host, lang=lang_code)
        if len(header_text) > max_header_w and len(display_host) > 6:
            overflow = len(header_text) - max_header_w
            keep = max(4, len(display_host) - overflow - 1)
            display_host = display_host[:keep] + "…"
            header_text = t("tui_header_title", version=__version__, host=display_host, lang=lang_code)

        safe_addstr(self.stdscr, 0, 0, " " * max_x, curses.color_pair(1) | curses.A_REVERSE)
        safe_addstr(self.stdscr, 0, 1, header_text, curses.color_pair(1) | curses.A_REVERSE | curses.A_BOLD, max_header_w)
        safe_addstr(self.stdscr, 0, max_x - len(search_status) - 2, search_status, curses.color_pair(3) | curses.A_REVERSE | curses.A_BOLD)

        # Determine footer shortcuts & adaptive height (1 line on wide terminals, 2 lines on compact)
        is_cat_reorder = self.reorder_mode and self.reorder_target == "categories"
        is_cmd_reorder = self.reorder_mode and self.reorder_target == "commands"
        if is_cat_reorder:
            shortcuts = t("tui_footer_reorder_cat")
        elif is_cmd_reorder:
            shortcuts = t("tui_footer_reorder_cmd")
        elif self.active_panel == "categories":
            shortcuts = t("tui_footer_categories")
        else:
            shortcuts = t("tui_footer_commands")

        footer_lines = wrap_footer_shortcuts(
            shortcuts,
            max(1, max_x - 2),
            max_lines=2 if max_y >= 14 else 1,
        )
        footer_h = len(footer_lines)

        # Main Layout Geometry
        main_y = 1
        main_h = max_y - 2 - footer_h

        # Left Column width (Categories + Commands List) vs Right Column (Detail View)
        left_w = max(30, int(max_x * 0.45))
        right_w = max_x - left_w

        # Divide Left Column into Categories (top 35%) and Commands List (bottom 65%)
        cat_h = max(5, int(main_h * 0.35))
        cmd_h = main_h - cat_h

        # Draw Borders
        cat_active_color = 3 if is_cat_reorder else (1 if self.active_panel == "categories" else 8)
        cmd_active_color = 3 if is_cmd_reorder else (1 if self.active_panel == "commands" else 8)
        cat_box_title = t("tui_panel_categories_reorder") if is_cat_reorder else t("tui_panel_categories")
        cmd_box_title = (
            t("tui_panel_commands_reorder", count=len(filtered_cmds))
            if is_cmd_reorder
            else t("tui_panel_commands", count=len(filtered_cmds))
        )

        draw_box(self.stdscr, main_y, 0, cat_h, left_w, cat_box_title, cat_active_color)
        draw_box(self.stdscr, main_y + cat_h, 0, cmd_h, left_w, cmd_box_title, cmd_active_color)
        draw_box(self.stdscr, main_y, left_w, main_h, right_w, t("tui_panel_detail"), 8)

        # Render Category List
        cat_start_y = main_y + 1
        max_visible_cats = cat_h - 2
        cat_scroll_offset = max(0, self.selected_cat_idx - max_visible_cats + 1) if max_visible_cats > 0 else 0

        for i in range(max_visible_cats):
            idx = cat_scroll_offset + i
            if idx >= len(self.categories):
                break
            cat_name = self.categories[idx]
            line_y = cat_start_y + i
            is_selected = (idx == self.selected_cat_idx)
            if is_selected and is_cat_reorder:
                attr = curses.color_pair(3) | curses.A_REVERSE | curses.A_BOLD
                prefix = "↕ "
            elif is_selected and self.active_panel == "categories":
                attr = curses.color_pair(2)
                prefix = "> "
            elif is_selected:
                attr = curses.color_pair(3) | curses.A_BOLD
                prefix = "> "
            else:
                attr = curses.A_NORMAL
                prefix = "  "
            safe_addstr(self.stdscr, line_y, 2, f"{prefix}{cat_name}", attr, left_w - 4)

        # Render Command List
        cmd_start_y = main_y + cat_h + 1
        max_visible_cmds = cmd_h - 2

        scroll_offset = max(0, self.selected_cmd_idx - max_visible_cmds + 1) if max_visible_cmds > 0 else 0

        for i in range(max_visible_cmds):
            cmd_idx = scroll_offset + i
            if cmd_idx >= len(filtered_cmds):
                break
            cmd_item = filtered_cmds[cmd_idx]
            line_y = cmd_start_y + i

            is_selected = (cmd_idx == self.selected_cmd_idx)
            if is_selected and is_cmd_reorder:
                attr = curses.color_pair(3) | curses.A_REVERSE | curses.A_BOLD
                prefix = "↕ "
            elif is_selected and self.active_panel == "commands":
                attr = curses.color_pair(2)
                prefix = "> "
            elif is_selected:
                attr = curses.A_BOLD
                prefix = "> "
            else:
                attr = curses.A_NORMAL
                prefix = "  "
            title = cmd_item.get("title", t("tui_untitled"))
            safe_addstr(self.stdscr, line_y, 2, f"{prefix}{title}", attr, left_w - 4)

        # Render Right Detail View
        if filtered_cmds and 0 <= self.selected_cmd_idx < len(filtered_cmds):
            curr_cmd = filtered_cmds[self.selected_cmd_idx]
            rx = left_w + 2
            ry = main_y + 1
            max_rw = right_w - 4

            # Title & Category
            title_lbl = t("tui_detail_title")
            safe_addstr(self.stdscr, ry, rx, title_lbl, curses.color_pair(3) | curses.A_BOLD)
            safe_addstr(self.stdscr, ry, rx + len(title_lbl), curr_cmd.get("title", ""), curses.A_BOLD, max(1, max_rw - len(title_lbl)))

            cat_lbl = t("tui_detail_category")
            safe_addstr(self.stdscr, ry + 1, rx, cat_lbl, curses.color_pair(3) | curses.A_BOLD)
            safe_addstr(self.stdscr, ry + 1, rx + len(cat_lbl), curr_cmd.get("category", ""), curses.A_NORMAL, max(1, max_rw - len(cat_lbl)))

            # Command Box / String
            safe_addstr(self.stdscr, ry + 3, rx, t("tui_detail_syntax"), curses.color_pair(1) | curses.A_BOLD)
            cmd_str = curr_cmd.get("command", "")
            safe_addstr(self.stdscr, ry + 4, rx + 1, f"$ {cmd_str}", curses.color_pair(4) | curses.A_BOLD, max_rw - 1)

            # Description
            safe_addstr(self.stdscr, ry + 6, rx, t("tui_detail_desc"), curses.color_pair(3) | curses.A_BOLD)
            desc_text = curr_cmd.get("description") or t("tui_detail_no_desc")
            # Wrap description across lines if long
            desc_lines = []
            words = desc_text.split()
            cur_line = ""
            for w in words:
                if len(cur_line) + len(w) + 1 <= max_rw:
                    cur_line += (" " if cur_line else "") + w
                else:
                    desc_lines.append(cur_line)
                    cur_line = w
            if cur_line:
                desc_lines.append(cur_line)

            for d_idx, d_line in enumerate(desc_lines[:4]):
                safe_addstr(self.stdscr, ry + 7 + d_idx, rx + 2, d_line, curses.A_NORMAL, max_rw - 2)

            params = curr_cmd.get("params", [])
            placeholders = extract_placeholders(cmd_str)

            p_start_y = ry + 12
            safe_addstr(self.stdscr, p_start_y, rx, t("tui_detail_params"), curses.color_pair(3) | curses.A_BOLD)

            if not placeholders:
                safe_addstr(self.stdscr, p_start_y + 1, rx + 2, t("tui_detail_no_params"), curses.A_DIM)
            else:
                params_dict = {p.get("name"): p for p in params}
                for p_i, p_name in enumerate(placeholders[:5]):
                    p_info = params_dict.get(p_name, {})
                    p_default = p_info.get("default", "")
                    p_desc = localize_param_description(p_name, p_info.get("description"))
                    p_line = t("tui_detail_param_line", name=p_name, desc=p_desc, default=p_default)
                    safe_addstr(self.stdscr, p_start_y + 1 + p_i, rx + 2, p_line, curses.color_pair(1), max_rw - 2)

            # Tags at bottom of detail panel
            tags = curr_cmd.get("tags", [])
            if tags:
                tags_str = t("tui_detail_tags", tags=", ".join(tags))
                safe_addstr(self.stdscr, main_y + main_h - 2, rx, tags_str, curses.color_pair(7), max_rw)
        else:
            rx = left_w + 2
            ry = main_y + 2
            safe_addstr(self.stdscr, ry, rx, t("tui_no_commands"), curses.color_pair(6))

        # Bottom Bar: Adaptive 1-or-2-row Shortcuts & Status
        footer_start_y = max_y - 1 - footer_h
        for f_idx, f_line in enumerate(footer_lines):
            row_y = footer_start_y + f_idx
            safe_addstr(self.stdscr, row_y, 0, " " * max_x, curses.color_pair(5))
            safe_addstr(self.stdscr, row_y, 1, f_line[:max_x - 2], curses.color_pair(5) | curses.A_BOLD)

        # Status line (Last row)
        safe_addstr(self.stdscr, max_y - 1, 0, " " * max_x, curses.A_NORMAL)
        safe_addstr(self.stdscr, max_y - 1, 1, self.status_msg[:max_x - 2], curses.color_pair(3))

        if self.search_mode:
            try:
                curses.curs_set(1)
            except curses.error:
                pass
            cursor_col = (max_x - len(search_status) - 2) + len(search_prefix) + len(self.query)
            if 0 <= cursor_col < max_x:
                self.stdscr.move(0, cursor_col)
        else:
            try:
                curses.curs_set(0)
            except curses.error:
                pass

        self.stdscr.refresh()


def launch_tui(language: Optional[str] = None):
    try:
        curses.wrapper(lambda stdscr: CmdHelperTUI(stdscr, language=language).run())
    except KeyboardInterrupt:
        pass
