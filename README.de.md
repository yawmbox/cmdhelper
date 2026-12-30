# CMDHELPER - Interaktiver Shell-Befehlshelfer für Konsole & SSH (MX-Linux / Debian)

[🇮🇹 Italiano](README.md) | [🇬🇧 English](README.en.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇵🇹 Português](README.pt.md) | 🇩🇪 **Deutsch**

**CMDHELPER** ist eine leichtgewichtige, extrem schnelle Terminal-TUI-Anwendung (Terminal User Interface) für MX-Linux und alle Debian-basierten Linux-Systeme – ideal für lokale Konsolen und **SSH**-Sitzungen.

Damit kannst du Shell-Befehle speichern, organisieren, durchsuchen, parametrisieren und schnell ausführen, ohne dir komplexe Optionen merken oder endlos im Verlauf blättern zu müssen.

---

## 🌟 Hauptfunktionen

- 🚀 **Keine externen Abhängigkeiten**: In reinem Python 3 entwickelt (`curses`, `json`, `subprocess`). Läuft sofort auf jedem Linux-/SSH-Server ohne Drittanbieter-Bibliotheken oder virtuelle Umgebungen.
- 🌍 **Mehrsprachig (6 Sprachen: IT, EN, FR, ES, PT, DE)**: Erkennt die Systemsprache automatisch (`LANG` / `LC_ALL`), ermöglicht die Sprachauswahl in der TUI per **`l`** (über ein Auswahlfenster, gespeichert in `commands.json`) oder per CLI-Flag `--lang it|en|fr|es|pt|de`.
- 🔍 **Sofortige Live-Suche**: Drücke `/` oder `s`, um Befehle nach Titel, Syntax, Beschreibung, Kategorie oder Tags zu filtern.
- 📋 **Geführte Parameter-Eingabe & Standardwerte**: Erkennt `{platzhalter}`-Parameter automatisch, erlaubt das Festlegen von Standardwerten und optionalen Beschreibungen direkt in der TUI (`a` / `m`) und öffnet vor der Ausführung ein Eingabefenster.
- ↕️ **Interaktives Sortieren, Klonen & Kategorieverwaltung**: Sortiere Befehle innerhalb jeder Gruppe — und auch die Kategorien selbst — per **`LEERTASTE`** + Pfeiltasten. Klone jeden Befehl mit **`y`**, um ihn direkt mit `m` anzupassen. Erstelle, benenne um und lösche Kategorien direkt im Kategorien-Feld.
- ✏️ **Schnellbearbeitung vor Ausführung**: Drücke `e`, um die endgültige Befehlszeile vor dem Ausführen frei anzupassen.
- 📂 **Persistente `cd`-Unterstützung**: `cd`-Befehle innerhalb von CMDHELPER aktualisieren das Arbeitsverzeichnis sowohl für nachfolgende Befehle in derselben Sitzung *als auch* beim Beenden automatisch in der Eltern-Shell (über die von `install.sh` eingerichteten Wrapper-Funktionen).
- 💾 **Portierbare JSON-Datenbank**: Gespeichert unter `~/.config/cmdhelper/commands.json` (unterstützt `XDG_CONFIG_HOME`) mit atomarem Speichern. Einfach zu sichern und zwischen Servern zu teilen.
- 🌐 **Vorbefüllt mit 37 nützlichen Befehlen**:
  - **Custom** (standardmäßig beim Start angezeigt, gefolgt von **Alle Befehle**)
  - Netzwerk & SSH (`ss`, `ip`, `scp`, `rsync`, `ping`, `ssh-copy-id`, `curl`)
  - Dateien & Archive (`tar.gz`, `find`, `grep`, `ln -s`)
  - System & Prozesse (`ps`, `systemctl`, `journalctl`, `pkill`)
  - Laufwerke & Speicher (`df`, `lsblk`, `du`, `mount`)
  - Benutzer & Rechte (`chmod -R`, `chown -R`, `usermod`)
  - APT-Pakete (`apt update/upgrade`, `apt search/install`, `autoremove`)
  - Git (`status`, `log --graph`, `commit`, `reset --soft`)
  - MX-Linux & Hardware (`inxi`, `lspci`, `uname`)

---

## 📦 Schnellinstallation

Führe das enthaltene Installationsskript aus:

```bash
./install.sh
```

Das Skript installiert `cmdhelper` in `~/.local/bin` (oder `/usr/local/bin` als `root`) und richtet die Shell-Wrapper-Funktionen `cmdhelper` und **`ch`** in `~/.bashrc` und `~/.zshrc` ein (inklusive persistentem `cd` beim Beenden).

Lade dein Shell-Profil neu, um die Funktionen sofort zu aktivieren:

```bash
source ~/.bashrc
```

---

## ⌨️ Verwendung

### 1. Terminal-Oberfläche (TUI)

Starte die interaktive Oberfläche:

```bash
cmdhelper
# oder mit dem Kurzbefehl
ch
# bestimmte Sprache für diese Sitzung erzwingen (it, en, fr, es, pt, de)
ch --lang de
ch --lang en
```

#### Tastenkürzel in der TUI

| Taste | Aktion |
| :--- | :--- |
| **`HOCH` / `RUNTER`** oder **`k` / `j`** | Durch Befehle oder Kategorien blättern |
| **`TAB`** / **`LINKS` / `RECHTS`** | Zwischen Kategorien-Feld und Befehlsliste wechseln |
| **`/`** oder **`s`** | Live-Suche aktivieren |
| **`ENTER`** | Parameter-Dialog öffnen (falls vorhanden) und Befehl ausführen |
| **`e`** | Befehlszeile vor der Ausführung schnell bearbeiten |
| **`a`** | Neuen Befehl hinzufügen (oder neue Kategorie im Kategorien-Feld erstellen) |
| **`m`** | Ausgewählten Befehl bearbeiten (oder Kategorie im Kategorien-Feld umbenennen) |
| **`y`** | Ausgewählten Befehl direkt darunter klonen (inkl. Tags & Standardwerte, direkt mit `m` bearbeitbar) |
| **`d`** oder **`ENTF`** | Ausgewählten Befehl löschen (oder Kategorie löschen – mit Wahl zwischen Verschieben nach `Custom` oder vollständigem Löschen) |
| **`LEERTASTE`** | Ausgewählten Befehl oder Kategorie sortieren (`HOCH`/`RUNTER` schieben, `LEERTASTE` fixieren, `ESC` abbrechen) |
| **`l`** | Sprachauswahl-Dialog öffnen (`IT`, `EN`, `FR`, `ES`, `PT`, `DE`) |
| **`c`** | `~/.config/cmdhelper/commands.json` in `nano` öffnen |
| **`?`** oder **`h`** | Hilfe- und Tastenkürzel-Ansicht öffnen |
| **`q`** oder **`ESC`** | CMDHELPER beenden (oder Suche/Sortierung/Dialog abbrechen) |

---

### 2. Kommandozeilen-Modus (CLI Direct)

Du kannst CMDHELPER auch direkt aus der Shell ohne TUI nutzen:

- **Gespeicherte Befehle suchen:**
  ```bash
  ch search ping
  ```

- **Alle gespeicherten Befehle nach Kategorie auflisten:**
  ```bash
  ch list
  ```

- **Neuen benutzerdefinierten Befehl hinzufügen:**
  ```bash
  ch add -t "ZIP-Archiv erstellen" -c "zip -r {archiv}.zip {ordner}" -cat "Archive" -d "Komprimiert einen Ordner als ZIP-Archiv"
  ```

- **Version anzeigen oder Sprache für jeden CLI-Unterbefehl festlegen:**
  ```bash
  ch --version
  ch --lang de list
  ch --lang en search ping
  ```

---

## 💡 Eigene Befehle mit Platzhaltern & Standardwerten

Verwende die Syntax `{parametername}` beim Hinzufügen oder Bearbeiten eines Befehls (über `a`/`m` in der TUI, `ch add` oder `~/.config/cmdhelper/commands.json`).

Beispiel:
```bash
rsync -avz --progress -e 'ssh -p {port}' {quelle} {benutzer}@{remote_host}:{ziel}
```

- Beim Speichern eines Befehls mit Platzhaltern in der TUI (`a` oder `m`) öffnet CMDHELPER automatisch das Fenster **Platzhalter-Parameter**, in dem du für jeden Parameter einen **Standardwert** (`ENTER`) und eine optionale **Beschreibung** (`D`) samt Live-Vorschau vor dem Speichern (`S`) festlegen kannst.
- Beim Ausführen (`ENTER`) füllt CMDHELPER diese Standardwerte automatisch vor.

---

## 🔧 Konfigurationsdatei

Alle Daten (Befehle, Standardwerte, eigene Kategorien, Kategoriereihenfolge und gewählte Sprache) werden als lesbares JSON gespeichert unter:
`~/.config/cmdhelper/commands.json`

Du kannst `commands.json` problemlos sichern oder auf andere Linux-Server und SSH-Umgebungen kopieren.

