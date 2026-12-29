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
   - In assenza di `category_order` personalizzato, `CommandDatabase.get_categories()` restituisce `["Custom", "Tutti i comandi"] + sorted(altre_categorie)` e la TUI parte su `"Custom"` (`selected_cat_idx = 0`).
   - L'utente può riordinare liberamente le categorie dal pannello Categorie con `SPAZIO` → `SU`/`GIÙ` → `SPAZIO` (`ESC` per annullare); l'ordine viene salvato nel campo opzionale `category_order` di `commands.json` via `CommandDatabase.move_category()`.
   - Il pannello Categorie supporta lo scorrimento verticale su terminali compatti.
2. **Gestione parametri segnaposto (`{param}`)**:
   - Regex segnaposto: `\{([a-zA-Z0-9_]+)\}` con deduplicazione in ordine di apparizione.
   - In aggiunta (`a`) e modifica (`m`) dalla TUI, se il comando contiene segnaposto, si apre automaticamente la modale `prompt_configure_params()` per impostare valore di `default` (`INVIO`) e `description` (`D`) di ogni parametro, con anteprima live e salvataggio (`S`/`C`) o annullamento (`ESC`).
   - Premere `ESC` in qualunque step di `prompt_add_edit_command()` annulla l'operazione senza modificare il database.
   - Tutti i testi nei modali (`prompt_parameter_values`, `prompt_configure_params`, `prompt_input`, `show_help_modal`, `draw_box`) rispettano `max_w = box_w - 4` per evitare overflow sui bordi su terminali 80x24.
3. **Riordino interattivo delle voci e delle categorie**:
   - `CommandDatabase.move_command()` scambia posizioni adiacenti nell'ambito del gruppo corrente all'interno dell'array `commands` (senza toccare l'ordine relativo degli altri gruppi).
   - `CommandDatabase.move_category()` riordina le categorie e salva `category_order`.
   - Nella TUI, sia sul pannello **Comandi** sia sul pannello **Categorie**: **`SPAZIO`** aggancia l'elemento (evidenziazione gialla + prefisso `↕ ` + titolo `[RIORDINO]`), **`SU`/`GIÙ`** (o `k`/`j`) lo sposta, **`SPAZIO`** lo fissa e salva su disco, **`ESC`** annulla ripristinando l'ordine precedente.
4. **Creazione, rinomina ed eliminazione categorie**:
   - `PROTECTED_CATEGORIES = ("Custom", "Tutti i comandi")` sono protette da rinomina ed eliminazione.
   - `custom_categories` (campo opzionale JSON) mantiene persistenti le categorie create vuote.
   - Dal pannello **Categorie**: **`a`** crea categoria (e la seleziona subito), **`m`** la rinomina aggiornando comandi e `category_order`, **`d`/`DEL`** la elimina (per categorie con comandi chiede se digitare `'sposta'` per spostarli in `Custom` o `'elimina'` per cancellarli).
   - Dal pannello **Comandi**: **`a`** precompila il campo categoria con la categoria attualmente selezionata (o `Custom` se su `Tutti i comandi`).

## Note di Deploy e Ambiente Utente
- `install.sh` **copia** (non fa symlink) i file in `~/.local/share/cmdhelper`: dopo modifiche al repository locale è necessario rieseguire `./install.sh` (oppure copiare i file aggiornati via `scp` su server remoti).
- L'utente utilizza CMDHELPER anche sul server remoto `qsecofr@vps641353` (installato in `/home/qsecofr/.local/share/cmdhelper`).

## Regole di Progetto (`.agents/rules/`)
- Mantenere sempre aggiornato `docs/database_structure.md`.
- Apporre sempre nuovi blocchi in `docs/develop-log-steps.md` con data e ora `(AAAA-MM-DD HH:MM:SS)` senza mai resettare lo storico.
- Mantenere aggiornato `MEMORY.md`.

