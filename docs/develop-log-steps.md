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

