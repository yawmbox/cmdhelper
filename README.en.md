# CMDHELPER - Interactive Shell Command Helper for Console & SSH (MX-Linux / Debian)

[🇮🇹 Italiano](README.md) | 🇬🇧 **English** | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇵🇹 Português](README.pt.md) | [🇩🇪 Deutsch](README.de.md)

**CMDHELPER** is a lightweight, fast terminal TUI (Terminal User Interface) application designed for MX-Linux and any Debian-based Linux system, ideal for local consoles and **SSH** sessions.

It lets you store, browse, organize, search, parameterize, and run shell commands without having to memorize complex flags or scroll endlessly through shell history.

---

## 🌟 Key Features

- 🚀 **Zero External Dependencies**: Built in pure Python 3 (`curses`, `json`, `subprocess`). Runs immediately on any Linux/SSH server with no third-party libraries or virtual environments required.
- 🌍 **Multilingual (6 Languages: IT, EN, FR, ES, PT, DE)**: Automatically detects your system locale (`LANG` / `LC_ALL`), lets you choose any language in the TUI with **`l`** (via a picker modal, persisted in `commands.json`), or override it per run with `--lang it|en|fr|es|pt|de`.
- 🔍 **Instant Live Search**: Press `/` or `s` to filter commands by title, syntax, description, category, or tags.
- 📋 **Guided Parameter Prompts & Defaults**: Automatically detects `{placeholder}` parameters, lets you configure default values and optional descriptions right from the TUI (`a` / `m`), and opens a modal to fill or confirm them before execution.
- ↕️ **Interactive Reordering, Cloning & Category Management**: Reorder commands inside any group—and reorder categories themselves—using **`SPACE`** + arrow keys. Quickly clone any command with **`y`** and tweak it with `m`. Create, rename, and delete custom categories directly from the Categories panel.
- ✏️ **On-the-Fly Quick Edit**: Press `e` to freely tweak the final command line before running it.
- 📂 **Persistent `cd` Support**: Running `cd` commands inside CMDHELPER updates the active directory for subsequent commands *and* switches your parent shell directory automatically on exit (via the shell wrapper installed by `install.sh`).
- 💾 **Portable JSON Database**: Stored at `~/.config/cmdhelper/commands.json` (respects `XDG_CONFIG_HOME`) with atomic writes. Easy to back up or share across servers.
- 🌐 **Pre-populated with 37 Useful Commands**:
  - **Custom** (displayed by default on startup, followed by **All commands**)
  - Network & SSH (`ss`, `ip`, `scp`, `rsync`, `ping`, `ssh-copy-id`, `curl`)
  - Files & Archives (`tar.gz`, `find`, `grep`, `ln -s`)
  - System & Processes (`ps`, `systemctl`, `journalctl`, `pkill`)
  - Disks & Storage (`df`, `lsblk`, `du`, `mount`)
  - Users & Permissions (`chmod -R`, `chown -R`, `usermod`)
  - APT Packages (`apt update/upgrade`, `apt search/install`, `autoremove`)
  - Git (`status`, `log --graph`, `commit`, `reset --soft`)
  - MX-Linux & Hardware (`inxi`, `lspci`, `uname`)

---

## 📦 Quick Installation

Run the included installer script:

```bash
./install.sh
```

The script installs `cmdhelper` in `~/.local/bin` (or `/usr/local/bin` when run as `root`) and configures the `cmdhelper` / **`ch`** shell wrapper functions in `~/.bashrc` and `~/.zshrc` (enabling persistent `cd` directory changes on exit).

Reload your shell profile to activate immediately:

```bash
source ~/.bashrc
```

---

## ⌨️ Usage

### 1. Terminal User Interface (TUI)

Launch the interactive interface:

```bash
cmdhelper
# or using the short command
ch
# force a specific language for this session (it, en, fr, es, pt, de)
ch --lang en
ch --lang fr
```

#### Keyboard Shortcuts in the TUI

| Key | Action |
| :--- | :--- |
| **`UP` / `DOWN`** or **`k` / `j`** | Scroll through commands or categories |
| **`TAB`** / **`LEFT` / `RIGHT`** | Switch between the Categories panel and the Commands panel |
| **`/`** or **`s`** | Activate live search filtering |
| **`ENTER`** | Open parameter prompt (if placeholders exist) and run the command |
| **`e`** | Quick-edit the raw command string before execution |
| **`a`** | Add a new command (or create a new category when in the Categories panel) |
| **`m`** | Edit the selected command (or rename the category when in the Categories panel) |
| **`y`** | Clone the selected command right below the original (preserving tags and parameter defaults, ready to edit with `m`) |
| **`d`** or **`DELETE`** | Delete the selected command (or delete the category, choosing whether to move its commands to `Custom` or delete all) |
| **`SPACE`** | Reorder the selected command or category (`UP`/`DOWN` to move, `SPACE` to lock & save, `ESC` to cancel) |
| **`l`** | Open the language selector modal (`IT`, `EN`, `FR`, `ES`, `PT`, `DE`) |
| **`c`** | Open `~/.config/cmdhelper/commands.json` in `nano` |
| **`?`** or **`h`** | Show the help & shortcuts modal |
| **`q`** or **`ESC`** | Quit CMDHELPER (or cancel active search/reorder/modal) |

---

### 2. Command-Line Mode (CLI Direct)

You can also interact with CMDHELPER directly from the shell without opening the TUI:

- **Search saved commands:**
  ```bash
  ch search ping
  ```

- **List all saved commands grouped by category:**
  ```bash
  ch list
  ```

- **Add a new custom command:**
  ```bash
  ch add -t "Create zip archive" -c "zip -r {archive}.zip {folder}" -cat "Archives" -d "Compresses a folder into a zip archive"
  ```

- **Show version or override language on any CLI subcommand:**
  ```bash
  ch --version
  ch --lang en list
  ch --lang it search ping
  ```

---

## 💡 Custom Commands with Placeholders & Default Values

Use `{parameter_name}` syntax when adding or editing a command (via `a`/`m` in the TUI, `ch add`, or `~/.config/cmdhelper/commands.json`).

Example:
```bash
rsync -avz --progress -e 'ssh -p {port}' {source} {user}@{remote_host}:{destination}
```

- When saving a command with placeholders in the TUI (`a` or `m`), CMDHELPER automatically opens the **Placeholder Params** modal so you can set a **default value** (`ENTER`) and an optional **description** (`D`) for each placeholder, with a live preview before saving (`S`).
- When executing the command (`ENTER`), CMDHELPER pre-fills those defaults in the parameter modal so you can run it in seconds.

---

## 🔧 Configuration File

All data (commands, parameter defaults, custom categories, category order, and language preference) is stored as readable JSON at:
`~/.config/cmdhelper/commands.json`

You can back up or copy `commands.json` across Linux servers and SSH environments.

