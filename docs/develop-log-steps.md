# CMDHELPER - Log delle Fasi di Sviluppo

Questo documento mantiene lo storico cronologico dettagliato di tutte le fasi di sviluppo del progetto. I nuovi blocchi vanno sempre aggiunti in coda senza mai resettare il contenuto precedente.

---

## (2026-10-24 19:56:23) — Inizializzazione Repository
- Creato il repository iniziale con file `LICENSE` (GPL).

## (2026-10-24 20:02:45) — Prima Implementazione Completa di CMDHELPER
- Realizzato l'entrypoint CLI/TUI `cmdhelper` con sottocomandi `search`, `list`, `add` e avvio TUI di default.
- Creato il layer di persistenza `cmdhelper_app/db.py` (`CommandDatabase`, `extract_placeholders`, storage JSON atomico in `~/.config/cmdhelper/commands.json`).
- Popolato il set iniziale di comandi utili in `cmdhelper_app/default_commands.py` (37 comandi suddivisi in 8 categorie).
- Implementata l'interfaccia terminale curses in `cmdhelper_app/tui.py` (pannello categorie, lista comandi, dettaglio comando, ricerca live, compilazione parametri, aggiunta/modifica/eliminazione comandi, editor config in `nano`, guida scorciatoie).
- Implementato il runner shell in `cmdhelper_app/runner.py`.
- Creati script di installazione `install.sh` (con alias `ch`), `README.md` e test unitari base in `tests/test_cmdhelper.py`.

## (2026-10-25 11:51:23) — Pulizia Configurazione Workspace
- Aggiornato `.gitignore` per escludere `CMDHELPER.code-workspace` dal tracciamento Git.

## (2026-11-24 19:03:35) — Categoria "Custom" Predefinita e Scorrimento Categorie
- Modificato `CommandDatabase.get_categories()` in `cmdhelper_app/db.py` affinché l'ordine sia sempre: `Custom` (prima posizione, visualizzata di default), seguita subito da `Tutti i comandi` e poi da tutte le altre categorie in ordine alfabetico senza duplicati.
- Normalizzato il filtro categoria in `CommandDatabase.filter()` (`c.get("category", "Generale").strip() == category`).
- Aggiornato il fallback di `CmdHelperTUI.get_current_category()` a `"Custom"` in `cmdhelper_app/tui.py`.
- Aggiunto lo scorrimento verticale al pannello Categorie in `CmdHelperTUI.draw_ui()` per garantire la visibilità di tutte le categorie anche su terminali compatti/SSH.
- Aggiunto il test unitario `test_categories_order_and_default` in `tests/test_cmdhelper.py` e verificata l'intera suite di test.

## (2026-12-27 22:01:34) — Configurazione Guidata Default e Descrizioni dei Placeholder in TUI
- Aggiunta la finestra modale `prompt_configure_params()` in `cmdhelper_app/tui.py`: quando un comando aggiunto (`a`) o modificato (`m`) contiene segnaposto `{param}`, la TUI apre un modale dedicato che elenca tutti i parametri estratti con:
  - navigazione (`SU/GIU`, `j/k`, `TAB`) con supporto allo scorrimento per molti parametri;
  - modifica del valore di **default** con `INVIO` (precompilato con il valore esistente in modifica);
  - modifica della **descrizione** opzionale con `D`;
  - anteprima live del comando con i default applicati;
  - salvataggio con `S` (o `C`) e annullamento con `ESC`.
- Integrata `prompt_configure_params()` in `prompt_add_edit_command()` passando i `params` configurati a `db.add_command()` e `db.update_command()` (mantenendo i default esistenti in caso di modifica e saltando il modale per comandi privi di segnaposto).
- Resa coerente la gestione di `ESC` su tutti gli step di `prompt_add_edit_command()` affinché annulli sempre l'operazione senza alterare dati esistenti.
- Aggiunti i test unitari `test_prompt_configure_params_modal` e `test_prompt_add_edit_command_with_param_defaults` in `tests/test_cmdhelper.py`.
- Creati i file di documentazione e memoria persistente richiesti dalle regole di progetto: `docs/database_structure.md`, `docs/develop-log-steps.md` e `MEMORY.md`.


## (2026-12-29 18:25:02) — Riordino Interattivo delle Voci nei Gruppi tramite Barra Spaziatrice
- Aggiunto il metodo `CommandDatabase.move_command()` in `cmdhelper_app/db.py` per spostare una voce su/giù di una posizione all'interno della categoria attiva (o in `Tutti i comandi`) scambiando gli slot nell'array `commands` senza alterare l'ordine relativo delle altre categorie e senza richiedere modifiche allo schema JSON.
- Implementata la modalità di riordino interattivo in `CmdHelperTUI` (`cmdhelper_app/tui.py`):
  - `start_reorder_mode()` attivata con **`SPAZIO`** sul pannello Comandi (con controlli quando il pannello attivo è Categorie, quando è attivo un filtro di ricerca o quando ci sono meno di 2 voci nel gruppo);
  - `handle_reorder_input()` con spostamento in tempo reale tramite `SU`/`GIÙ` (`k`/`j`), conferma e salvataggio su disco premendo nuovamente **`SPAZIO`**, e annullamento con ripristino completo dell'ordine originale tramite **`ESC`**;
  - feedback visivo dedicato in `draw_ui()` (prefisso `↕ `, evidenziazione in giallo invertito, bordo giallo con titolo `[RIORDINO]`, barra scorciatoie contestuale nel footer) e aggiornamento di `show_help_modal()`.
- Aggiunto il test unitario `test_move_command_and_tui_reorder` in `tests/test_cmdhelper.py`.
- Aggiornati `README.md`, `docs/database_structure.md`, `docs/develop-log-steps.md` e `MEMORY.md`.

## (2026-12-29 18:32:26) — Riordino Categorie con Barra Spaziatrice e Fix Overflow Modali
- Aggiunta la persistenza dell'ordine personalizzato delle categorie nel database JSON tramite campo opzionale `category_order` in `cmdhelper_app/db.py` (`load()`, `save()`, `get_categories()`, `move_category()`), mantenendo piena retrocompatibilità con il default `Custom` → `Tutti i comandi` → altre ordinate e accodando automaticamente eventuali nuove categorie.
- Estesa la modalità di riordino con **`SPAZIO`** in `CmdHelperTUI` (`cmdhelper_app/tui.py`) anche al pannello **Categorie** (`reorder_target = "categories" | "commands"`): aggancio con `SPAZIO`, spostamento con `SU`/`GIÙ` (`k`/`j`), salvataggio con `SPAZIO`, annullamento con `ESC`, feedback visivo dedicato (`Categorie [RIORDINO]`, bordo giallo, prefisso `↕ `, barra footer contestuale).
- Risolto l'overflow di testo sul bordo destro inferiore del modale `prompt_parameter_values()` (la barra scorciatoie da 78 caratteri superava la larghezza interna di 72 colonne su terminale 80x24 sovrascrivendo il bordo `║`), riducendo la stringa a 69 caratteri (`[C] Esegui`) e applicando `max_w = box_w - 4` in tutti i modali (`prompt_parameter_values`, `prompt_input`, `show_help_modal`, `draw_box`).
- Aggiunti i test unitari `test_move_category_and_tui_category_reorder` e `test_parameter_values_modal_no_right_border_overflow` in `tests/test_cmdhelper.py`.
- Aggiornati `README.md`, `docs/database_structure.md`, `docs/develop-log-steps.md` e `MEMORY.md`.

## (2026-12-29 18:41:23) — Creazione, Rinomina ed Eliminazione delle Categorie
- Aggiunta la gestione CRUD delle categorie in `cmdhelper_app/db.py`:
  - campo opzionale `custom_categories` in `commands.json` per rendere persistenti anche le categorie vuote create dall'utente;
  - `PROTECTED_CATEGORIES = ("Custom", "Tutti i comandi")` per impedire rinomina ed eliminazione delle categorie di sistema;
  - `add_category()` con validazione duplicati case-insensitive;
  - `rename_category()` con aggiornamento atomico di tutti i comandi del gruppo, di `custom_categories` e preservazione della posizione in `category_order`;
  - `delete_category(name, delete_commands=False)` con scelta tra spostamento sicuro dei comandi in `Custom` oppure eliminazione definitiva di categoria e comandi.
- Rese contestuali al pannello attivo le scorciatoie **`a`**, **`m`**, **`d`/`DELETE`** in `CmdHelperTUI` (`cmdhelper_app/tui.py`) tramite `handle_add_category()`, `handle_rename_category()` e `handle_delete_category()`:
  - barra scorciatoie footer dedicata quando il focus è sul pannello **Categorie** (`[A] Nuova Cat.  [M] Rinomina Cat.  [D] Elimina Cat.  [SPAZIO] Riordina  [TAB] Comandi`);
  - aggiunta comando (`a` nel pannello Comandi) ora precompila automaticamente la categoria attualmente selezionata (o `Custom` se ci si trova su `Tutti i comandi`);
  - aggiornata la schermata guida `?` (`show_help_modal`).
- Aggiunto il test unitario `test_category_crud_db_and_tui` in `tests/test_cmdhelper.py`.
- Aggiornati `README.md`, `docs/database_structure.md`, `docs/develop-log-steps.md` e `MEMORY.md`.
