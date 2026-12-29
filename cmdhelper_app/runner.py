"""
Execution handler for CMDHELPER.
Suspends curses terminal mode, runs command in bash/zsh shell (tracking directory
changes for subsequent commands and the parent shell wrapper), and restores TUI state.
"""

import os
import sys
import subprocess
import curses
import tempfile
from typing import Optional, Tuple
from .i18n import t


def execute_shell_command(command_str: str) -> Tuple[int, Optional[str]]:
    """
    Executes command_str in the user's shell while tracking working directory changes.
    If the command changes directory (e.g. 'cd /path' or 'cd /path && ls'):
      - updates this process's cwd via os.chdir() so subsequent commands run there;
      - writes the new directory path to CMDHELPER_LAST_DIR_FILE (if set by the shell wrapper)
        so the parent interactive shell switches directory when CMDHELPER exits.
    Returns (returncode, new_cwd_if_changed_else_None).
    """
    shell = os.environ.get("SHELL", "/bin/bash")
    old_cwd = os.getcwd()
    changed_cwd: Optional[str] = None
    returncode = -1

    fd, pwd_file = tempfile.mkstemp(prefix="cmdhelper_pwd_")
    os.close(fd)

    env = os.environ.copy()
    env["CMDHELPER_PWD_FILE"] = pwd_file

    # EXIT trap captures final pwd in bash, zsh, and POSIX sh while preserving $?
    wrapped_cmd = f"trap 'pwd > \"$CMDHELPER_PWD_FILE\"' EXIT\n{command_str}\n"

    try:
        res = subprocess.run(wrapped_cmd, shell=True, executable=shell, env=env)
        returncode = res.returncode
    finally:
        try:
            with open(pwd_file, "r", encoding="utf-8", errors="replace") as f:
                new_cwd = f.read().rstrip("\r\n")
        except Exception:
            new_cwd = ""
        try:
            os.unlink(pwd_file)
        except OSError:
            pass

        if new_cwd and new_cwd != old_cwd and os.path.isdir(new_cwd):
            try:
                os.chdir(new_cwd)
                os.environ["OLDPWD"] = old_cwd
                os.environ["PWD"] = new_cwd
                changed_cwd = new_cwd
            except OSError:
                changed_cwd = None

            last_dir_file = os.environ.get("CMDHELPER_LAST_DIR_FILE", "").strip()
            if changed_cwd and last_dir_file:
                try:
                    with open(last_dir_file, "w", encoding="utf-8") as f:
                        f.write(changed_cwd + "\n")
                except OSError:
                    pass

    return returncode, changed_cwd


def run_command_in_terminal(stdscr, command_str: str) -> int:
    """
    Temporarily suspends curses, executes command_str via user's shell,
    waits for user to press ENTER, then restores curses mode.
    Returns the process returncode.
    """
    # 1. Exit curses mode temporarily
    curses.endwin()
    sys.stdout.write("\033[H\033[2J")  # Clear terminal screen
    sys.stdout.flush()

    border = "=" * 70
    print(f"\033[1;34m{border}\033[0m")
    print(f"\033[1;32m{t('runner_exec_header')}\033[0m")
    print(f"\033[1;33m  $ {command_str}\033[0m")
    print(f"\033[1;34m{border}\033[0m\n")

    returncode = -1
    changed_cwd: Optional[str] = None
    try:
        returncode, changed_cwd = execute_shell_command(command_str)
    except KeyboardInterrupt:
        print(f"\n\033[1;31m{t('runner_interrupted')}\033[0m")
    except Exception as e:
        print(f"\n\033[1;31m{t('runner_error', error=e)}\033[0m")

    print(f"\n\033[1;34m{border}\033[0m")
    if returncode == 0:
        print(f"\033[1;32m{t('runner_ok')}\033[0m")
    elif returncode > 0:
        print(f"\033[1;31m{t('runner_fail', code=returncode)}\033[0m")
    if changed_cwd:
        print(f"\033[1;36m{t('runner_cwd_changed', path=changed_cwd)}\033[0m")
    print(f"\033[1;34m{border}\033[0m")

    try:
        input(f"\n\033[1;36m{t('runner_press_enter')}\033[0m")
    except (KeyboardInterrupt, EOFError):
        pass

    # Re-initialize curses screen
    stdscr.clear()
    curses.doupdate()
    return returncode
