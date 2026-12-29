# MEMORY - Memoria Persistente Progetto CMDHELPER

## Panoramica del Progetto
- **Nome**: CMDHELPER (`cmdhelper`, alias `ch`)
- **Scopo**: Assistente interattivo TUI/CLI per memorizzare, cercare, parametrizzare ed eseguire comandi shell su sistemi Linux (MX-Linux / Debian) e sessioni SSH.
- **Stack**: Python 3 puro (zero dipendenze esterne: `curses`, `json`, `subprocess`, `argparse`, `re`, `uuid`, `pathlib`, `unittest`).

## Struttura Principale
- `cmdhelper`: Entrypoint CLI (`search`, `list`, `add`) e avvio TUI di default.
- `cmdhelper_app/db.py`: Layer dati `CommandDatabase` + `extract_placeholders()`. Persistenza JSON atomica in `~/.config/cmdhelper/commands.json` (o `$XDG_CONFIG_HOME/cmdhelper/commands.json`).
- `cmdhelper_app/default_commands.py`: Set predefinito `DEFAULT_COMMANDS` (37 comandi in 8 categorie).
- `cmdhelper_app/tui.py`: Interfaccia curses `CmdHelperTUI` e modali (`prompt_input`, `prompt_parameter_values`, `prompt_configure_params`, `prompt_add_edit_command`, `show_help_modal`).
- `cmdhelper_app/runner.py`: Esecuzione dei comandi in shell sospendendo e ripristinando curses.
- `install.sh`: Copia `cmdhelper` e `cmdhelper_app/` in `~/.local/share/cmdhelper` (o `/usr/local/lib/cmdhelper` da root), crea wrapper in `~/.local/bin/cmdhelper` e aggiunge `alias ch='cmdhelper'` a `~/.bashrc` e `~/.zshrc`.
- `tests/test_cmdhelper.py`: Suite di unit test (`python3 -m unittest discover -s tests -v`).
- `docs/database_structure.md`: Documentazione aggiornata della struttura dati JSON.
- `docs/develop-log-steps.md`: Storico incrementale delle fasi di sviluppo con timestamp `(AAAA-MM-DD HH:MM:SS)`.

## Decisioni di Design e Comportamenti Attivi
1. **Ordine e default delle categorie**:
   - `CommandDatabase.get_categories()` restituisce sempre `["Custom", "Tutti i comandi"] + sorted(altre_categorie)`.
   - All'avvio della TUI la categoria selezionata di default è `"Custom"` (`selected_cat_idx = 0`), anche se inizialmente vuota.
   - Il pannello Categorie supporta lo scorrimento verticale su terminali compatti.
2. **Gestione parametri segnaposto (`{param}`)**:
   - Regex segnaposto: `\{([a-zA-Z0-9_]+)\}` con deduplicazione in ordine di apparizione.
   - In aggiunta (`a`) e modifica (`m`) dalla TUI, se il comando contiene segnaposto, si apre automaticamente la modale `prompt_configure_params()` per impostare valore di `default` (`INVIO`) e `description` (`D`) di ogni parametro, con anteprima live e salvataggio (`S`/`C`) o annullamento (`ESC`).
   - Premere `ESC` in qualunque step di `prompt_add_edit_command()` annulla l'operazione senza modificare il database.

## Note di Deploy e Ambiente Utente
- `install.sh` **copia** (non fa symlink) i file in `~/.local/share/cmdhelper`: dopo modifiche al repository locale è necessario rieseguire `./install.sh` (oppure copiare i file aggiornati via `scp` su server remoti).
- L'utente utilizza CMDHELPER anche sul server remoto `qsecofr@vps641353` (installato in `/home/qsecofr/.local/share/cmdhelper`).

## Regole di Progetto (`.agents/rules/`)
- Mantenere sempre aggiornato `docs/database_structure.md`.
- Apporre sempre nuovi blocchi in `docs/develop-log-steps.md` con data e ora `(AAAA-MM-DD HH:MM:SS)` senza mai resettare lo storico.
- Mantenere aggiornato `MEMORY.md`.

