"""
Lightweight zero-dependency internationalization (i18n) module for CMDHELPER.
Supports Italian ('it') and English ('en') with system locale auto-detection
and runtime language switching.
"""

import locale
import os
from typing import Dict, Optional

SUPPORTED_LANGUAGES = ("it", "en")

ALL_COMMANDS_LABELS: Dict[str, str] = {
    "it": "Tutti i comandi",
    "en": "All commands",
}
ALL_COMMANDS_ALIASES = frozenset(ALL_COMMANDS_LABELS.values())

_current_lang: Optional[str] = None


def normalize_language(lang: Optional[str]) -> Optional[str]:
    """Normalizes a language code or locale string to 'it' or 'en', or None if unrecognized."""
    if not lang or not isinstance(lang, str):
        return None
    cleaned = lang.strip().lower().replace("-", "_")
    if not cleaned:
        return None
    base = cleaned.split(".")[0].split("_")[0]
    if base in SUPPORTED_LANGUAGES:
        return base
    return None


def detect_system_language() -> str:
    """Detects preferred language from environment variables or system locale ('it' or 'en')."""
    for env_var in ("CMDHELPER_LANG", "LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        val = os.environ.get(env_var, "").strip()
        if not val:
            continue
        first = val.split(":")[0]
        norm = normalize_language(first)
        if norm:
            return norm
        # If an explicit non-empty locale is set (e.g. C, POSIX, fr_FR), default to English
        return "en"

    try:
        loc_lang, _ = locale.getlocale()
        norm = normalize_language(loc_lang)
        if norm:
            return norm
    except Exception:
        pass

    return "en"


def get_language() -> str:
    """Returns the currently active language ('it' or 'en')."""
    if _current_lang in SUPPORTED_LANGUAGES:
        return _current_lang
    return detect_system_language()


def set_language(lang: Optional[str]) -> str:
    """Sets the active runtime language (or None to revert to auto-detection)."""
    global _current_lang
    if lang is None:
        _current_lang = None
    else:
        norm = normalize_language(lang)
        if norm:
            _current_lang = norm
    return get_language()


def toggle_language() -> str:
    """Switches active language between 'it' and 'en' and returns the new language."""
    new_lang = "en" if get_language() == "it" else "it"
    return set_language(new_lang)


def get_all_commands_label(lang: Optional[str] = None) -> str:
    """Returns the localized label for the virtual 'All commands' category."""
    active = normalize_language(lang) or get_language()
    return ALL_COMMANDS_LABELS.get(active, ALL_COMMANDS_LABELS["en"])


def is_all_commands_category(cat: Optional[str]) -> bool:
    """Returns True if cat matches any localized label of the 'All commands' virtual category."""
    if not cat:
        return False
    return cat.strip().lower() in {label.lower() for label in ALL_COMMANDS_ALIASES}


def is_protected_category(cat: Optional[str]) -> bool:
    """Returns True if cat is a system category ('Custom' or 'All commands' / 'Tutti i comandi')."""
    if not cat:
        return False
    cleaned = cat.strip()
    return cleaned.lower() == "custom" or is_all_commands_category(cleaned)


TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "it": {
        # DB defaults
        "default_custom_title": "Comando personalizzato",
        "clone_suffix_word": "copia",
        "param_default_desc": "Valore per {name}",
        "param_label_fallback": "Parametro {name}",
        "param_label_braces": "Parametro {{{name}}}",
        # CLI
        "cli_desc": "CMDHELPER: Assistente interattivo per la memoria dei comandi shell su MX-Linux / SSH.",
        "cli_lang_help": "Lingua interfaccia ('it' o 'en'; default: rilevata dal sistema o salvata)",
        "cli_subcommands_help": "Sotto-comandi disponibili",
        "cli_search_help": "Cerca comandi da riga di comando",
        "cli_search_query_help": "Termine di ricerca",
        "cli_list_help": "Elenca tutti i comandi salvati divisi per categoria",
        "cli_add_help": "Aggiungi un nuovo comando personalizzato",
        "cli_add_title_help": "Titolo del comando",
        "cli_add_cmd_help": "Sintassi del comando shell (usa {param} per segnaposto)",
        "cli_add_cat_help": "Categoria del comando",
        "cli_add_desc_help": "Descrizione opzionale",
        "cli_add_tags_help": "Tag separati da virgola",
        "cli_list_header": "CMDHELPER - Elenco Comandi Salvati ({count} comandi in {path})",
        "cli_search_header": "Risultati di ricerca per: '{query}' ({count} trovati)",
        "cli_search_empty": "  Nessun comando corrispondente trovato.",
        "cli_add_success": "Comando aggiunto con successo!",
        "cli_add_label_title": "  Titolo:    {value}",
        "cli_add_label_cat": "  Categoria: {value}",
        "cli_add_label_cmd": "  Comando:   {value}",
        # Runner
        "runner_exec_header": "[CMDHELPER] Esecuzione comando shell:",
        "runner_interrupted": "Esecuzione interrotta dall'utente (Ctrl+C).",
        "runner_error": "Errore durante l'esecuzione: {error}",
        "runner_ok": "Comando completato con successo (Codice di uscita: 0).",
        "runner_fail": "Comando terminato con codice di errore: {code}.",
        "runner_cwd_changed": "Directory corrente aggiornata: {path}",
        "runner_press_enter": "Premere INVIO per tornare a CMDHELPER...",
        # TUI Modals - prompt_input
        "modal_input_hint": "[ENTER] Conferma   [ESC] Annulla",
        # TUI Modals - prompt_parameter_values
        "modal_param_single_title": "Valore per {{{name}}}",
        "modal_params_title": "Compilazione Parametri: {title}",
        "modal_params_prompt": "Inserisci i valori per ciascun parametro:",
        "modal_preview_label": "Anteprima: ",
        "modal_params_hint": "[SU/GIU] Naviga  [INVIO] Modifica  [C] Esegui  [E] Raw  [ESC] Annulla",
        "modal_raw_edit_title": "Modifica Comando Finale",
        "modal_raw_edit_prompt": "Modifica il comando prima dell'esecuzione:",
        # TUI Modals - prompt_configure_params
        "modal_cfg_params_title": "Parametri Segnaposto ({curr}/{total})",
        "modal_cfg_cmd_label": "Comando: ",
        "modal_cfg_default_prefix": "  Default: [",
        "modal_cfg_hint": "[SU/GIU] Naviga  [INVIO] Default  [D] Desc  [S] Salva  [ESC] Annulla",
        "modal_cfg_def_title": "Default per {{{name}}}",
        "modal_cfg_def_prompt": "Valore di default per {{{name}}} (vuoto se nessuno):",
        "modal_cfg_desc_title": "Descrizione per {{{name}}}",
        "modal_cfg_desc_prompt": "Descrizione opzionale per {{{name}}}:",
        # TUI Modals - prompt_add_edit_command
        "modal_edit_cmd_title": "Modifica Comando",
        "modal_add_cmd_title": "Aggiungi Nuovo Comando",
        "modal_step1_title": "1. Titolo del comando (es. Backup cartella):",
        "modal_step2_cat": "2. Categoria (es. Rete, Archivi, Custom):",
        "modal_step3_cmd": "3. Sintassi del comando (usa {param} per i segnaposto):",
        "modal_step4_desc": "4. Descrizione (opzionale):",
        "modal_step5_tags": "5. Tag separati da virgola (opzionale):",
        # TUI Help Modal
        "help_title": "Guida & Scorciatoie CMDHELPER",
        "help_nav_section": "Scorciatoie di Navigazione:",
        "help_nav_move": "  SU / GIU / k / j     : Scorrere tra i comandi o categorie",
        "help_nav_tab": "  TAB / SINISTRA / DES : Passare dal pannello Categorie al pannello Lista",
        "help_nav_search": "  /  oppure  s         : Attivare la ricerca in tempo reale",
        "help_nav_esc": "  ESC                  : Annullare ricerca, riordino o chiudere i menu",
        "help_actions_section": "Azioni sui Comandi e Categorie:",
        "help_act_enter": "  INVIO / ENTER        : Apri dialogo parametri ed esegui il comando",
        "help_act_e": "  e                    : Modifica rapida della riga di comando prima dell'esecuzione",
        "help_act_a": "  a                    : Aggiungi comando (o nuova categoria dal pannello Categorie)",
        "help_act_m": "  m                    : Modifica comando (o rinomina categoria dal pannello Categorie)",
        "help_act_y": "  y                    : Clona il comando selezionato (pronto da modificare con 'm')",
        "help_act_d": "  d / DELETE           : Elimina comando (o elimina categoria dal pannello Categorie)",
        "help_act_space": "  SPAZIO               : Riordina comando o categoria (SU/GIU, poi SPAZIO)",
        "help_act_l": "  l                    : Cambia lingua dell'interfaccia (IT / EN)",
        "help_act_c": "  c                    : Apri il file di configurazione JSON in nano",
        "help_act_help": "  ? / h                : Mostra questa schermata di aiuto",
        "help_act_q": "  q                    : Esci da CMDHELPER",
        "help_ph_section": "Uso dei Segnaposto nei Comandi Personalizzati:",
        "help_ph_1": "  Inserisci parametri tra graffe, ad esempio: rsync -avz {sorgente} {destinazione}",
        "help_ph_2": "  Quando selezioni il comando, CMDHELPER ti chiederà i valori!",
        "help_footer": "Premere un tasto qualsiasi per tornare a CMDHELPER...",
        # TUI Main UI
        "tui_terminal_small": "Ridimensionare il terminale (Minimo 50x12)",
        "tui_header_title": " CMDHELPER v{version} - Helper Comandi Shell [{lang}] ",
        "tui_search_prompt": " [Premi '/' per cercare]",
        "tui_search_query": " [Cerca: '{query}']",
        "tui_search_active_prefix": " [RICERCA: ",
        "tui_panel_categories": "Categorie",
        "tui_panel_categories_reorder": "Categorie [RIORDINO]",
        "tui_panel_commands": "Comandi ({count})",
        "tui_panel_commands_reorder": "Comandi ({count}) [RIORDINO]",
        "tui_panel_detail": "Dettaglio Comando",
        "tui_untitled": "Senza Titolo",
        "tui_detail_title": "Titolo: ",
        "tui_detail_category": "Categoria: ",
        "tui_detail_syntax": "Sintassi Comando:",
        "tui_detail_desc": "Descrizione:",
        "tui_detail_no_desc": "Nessuna descrizione fornita.",
        "tui_detail_params": "Parametri Segnaposto:",
        "tui_detail_no_params": "(Nessun parametro richiesto)",
        "tui_detail_param_line": "• {{{name}}}: {desc} (def: '{default}')",
        "tui_detail_tags": "Tag: {tags}",
        "tui_no_commands": "Nessun comando trovato.",
        "tui_footer_reorder_cat": "[SU/GIU] Sposta categoria   [SPAZIO] Fissa posizione   [ESC] Annulla",
        "tui_footer_reorder_cmd": "[SU/GIU] Sposta voce   [SPAZIO] Fissa posizione   [ESC] Annulla riordino",
        "tui_footer_categories": "[A] Nuova Cat.  [M] Rinomina  [D] Elimina  [SPAZIO] Riordina  [L] Lingua  [?] Guida  [Q] Esci",
        "tui_footer_commands": "[ENTER] Esegui  [E] Mod.  [A] Nuovo  [M] Modifica  [Y] Clona  [D] Elimina  [SPAZIO] Riordina  [L] IT/EN  [?] Guida",
        # TUI Status messages & dialogs
        "status_welcome": "Premere INVIO per compilare ed eseguire il comando. Premi '?' per l'aiuto.",
        "status_search_active": "Modalità ricerca attiva. Digita per filtrare. [ESC] per uscire.",
        "status_search_done": "Filtro di ricerca completato.",
        "status_search_applied": "Filtro applicato: '{query}'",
        "status_executed": "Eseguito: {cmd}",
        "status_cmd_added": "Nuovo comando aggiunto con successo!",
        "status_cmd_updated": "Comando aggiornato con successo!",
        "status_cmd_cloned": "Clonato '{title}'! Premi 'm' per modificarlo.",
        "status_clone_select_cmd_panel": "Spostati sul pannello Comandi (TAB) per clonare una voce.",
        "status_cmd_deleted": "Comando eliminato.",
        "status_config_reloaded": "File di configurazione riaperto: {path}",
        "status_lang_changed": "Lingua impostata: Italiano",
        "modal_fast_edit_title": "Modifica Rapida Comando",
        "modal_fast_edit_prompt": "Modifica il comando da eseguire:",
        "modal_del_cmd_title": "Conferma Eliminazione",
        "modal_del_cmd_prompt": "Eliminare '{title}'? Digita 'si' per confermare:",
        # Category CRUD dialogs & status
        "modal_add_cat_title": "Nuova Categoria",
        "modal_add_cat_prompt": "Nome della nuova categoria (es. Docker, Backup):",
        "status_cat_invalid": "Nome categoria non valido.",
        "status_cat_exists": "Esiste già una categoria chiamata '{name}'.",
        "status_cat_created": "Categoria '{name}' creata con successo!",
        "status_cat_protected_rename": "La categoria '{name}' è di sistema e non può essere rinominata.",
        "modal_rename_cat_title": "Rinomina Categoria",
        "modal_rename_cat_prompt": "Nuovo nome per '{name}':",
        "status_cat_rename_exists": "Impossibile rinominare: esiste già una categoria '{name}'.",
        "status_cat_renamed": "Categoria rinominata in '{name}'.",
        "status_cat_protected_delete": "La categoria '{name}' è di sistema e non può essere eliminata.",
        "modal_del_cat_title": "Elimina Categoria: {name}",
        "modal_del_cat_empty_prompt": "Categoria vuota. Digita 'si' per confermare l'eliminazione:",
        "modal_del_cat_nonempty_prompt": "{label_cmds}: digita 'sposta' (in Custom) o 'elimina' (tutto):",
        "count_one_cmd": "1 comando",
        "count_many_cmds": "{count} comandi",
        "status_cat_del_cancelled": "Eliminazione categoria annullata.",
        "status_cat_deleted_empty": "Categoria '{name}' eliminata.",
        "status_cat_deleted_all": "Categoria '{name}' e {label_cmds} eliminati.",
        "status_cat_deleted_moved": "Categoria '{name}' eliminata ({label_cmds} spostati in Custom).",
        # Reorder status
        "status_reorder_need_2_cats": "Servono almeno 2 categorie per riordinare.",
        "status_reorder_cat_start": "Riordino categoria '{name}': SU/GIU per spostare, SPAZIO per fissare, ESC per annullare.",
        "status_reorder_clear_search": "Rimuovi il filtro di ricerca prima di riordinare le voci.",
        "status_reorder_need_2_cmds": "Servono almeno 2 comandi nel gruppo per riordinare.",
        "status_reorder_cmd_start": "Riordino '{title}': SU/GIU per spostare, SPAZIO per fissare, ESC per annullare.",
        "status_reorder_cat_saved": "Nuovo ordine delle categorie salvato!",
        "status_reorder_cmd_saved": "Nuovo ordine dei comandi salvato!",
        "status_reorder_unchanged": "Posizione confermata (nessuna modifica).",
        "status_reorder_cat_cancelled": "Riordino categorie annullato.",
        "status_reorder_cmd_cancelled": "Riordino annullato.",
    },
    "en": {
        # DB defaults
        "default_custom_title": "Custom command",
        "clone_suffix_word": "copy",
        "param_default_desc": "Value for {name}",
        "param_label_fallback": "Parameter {name}",
        "param_label_braces": "Parameter {{{name}}}",
        # CLI
        "cli_desc": "CMDHELPER: Interactive TUI/CLI shell command assistant for Linux / SSH.",
        "cli_lang_help": "Interface language ('it' or 'en'; default: auto-detected or saved)",
        "cli_subcommands_help": "Available subcommands",
        "cli_search_help": "Search commands from the command line",
        "cli_search_query_help": "Search query",
        "cli_list_help": "List all saved commands grouped by category",
        "cli_add_help": "Add a new custom command",
        "cli_add_title_help": "Command title",
        "cli_add_cmd_help": "Shell command template (use {param} for placeholders)",
        "cli_add_cat_help": "Command category",
        "cli_add_desc_help": "Optional description",
        "cli_add_tags_help": "Comma-separated tags",
        "cli_list_header": "CMDHELPER - Saved Commands ({count} commands in {path})",
        "cli_search_header": "Search results for: '{query}' ({count} found)",
        "cli_search_empty": "  No matching commands found.",
        "cli_add_success": "Command added successfully!",
        "cli_add_label_title": "  Title:    {value}",
        "cli_add_label_cat": "  Category: {value}",
        "cli_add_label_cmd": "  Command:  {value}",
        # Runner
        "runner_exec_header": "[CMDHELPER] Running shell command:",
        "runner_interrupted": "Execution interrupted by user (Ctrl+C).",
        "runner_error": "Error during execution: {error}",
        "runner_ok": "Command completed successfully (Exit code: 0).",
        "runner_fail": "Command exited with error code: {code}.",
        "runner_cwd_changed": "Working directory changed to: {path}",
        "runner_press_enter": "Press ENTER to return to CMDHELPER...",
        # TUI Modals - prompt_input
        "modal_input_hint": "[ENTER] Confirm   [ESC] Cancel",
        # TUI Modals - prompt_parameter_values
        "modal_param_single_title": "Value for {{{name}}}",
        "modal_params_title": "Fill Parameters: {title}",
        "modal_params_prompt": "Enter values for each parameter:",
        "modal_preview_label": "Preview:   ",
        "modal_params_hint": "[UP/DN] Navigate  [ENTER] Edit  [C] Run  [E] Raw  [ESC] Cancel",
        "modal_raw_edit_title": "Edit Final Command",
        "modal_raw_edit_prompt": "Edit command before execution:",
        # TUI Modals - prompt_configure_params
        "modal_cfg_params_title": "Placeholder Params ({curr}/{total})",
        "modal_cfg_cmd_label": "Command: ",
        "modal_cfg_default_prefix": "  Default: [",
        "modal_cfg_hint": "[UP/DN] Navigate  [ENTER] Default  [D] Desc  [S] Save  [ESC] Cancel",
        "modal_cfg_def_title": "Default for {{{name}}}",
        "modal_cfg_def_prompt": "Default value for {{{name}}} (leave empty if none):",
        "modal_cfg_desc_title": "Description for {{{name}}}",
        "modal_cfg_desc_prompt": "Optional description for {{{name}}}:",
        # TUI Modals - prompt_add_edit_command
        "modal_edit_cmd_title": "Edit Command",
        "modal_add_cmd_title": "Add New Command",
        "modal_step1_title": "1. Command title (e.g. Folder backup):",
        "modal_step2_cat": "2. Category (e.g. Network, Archives, Custom):",
        "modal_step3_cmd": "3. Command syntax (use {param} for placeholders):",
        "modal_step4_desc": "4. Description (optional):",
        "modal_step5_tags": "5. Comma-separated tags (optional):",
        # TUI Help Modal
        "help_title": "CMDHELPER Help & Shortcuts",
        "help_nav_section": "Navigation Shortcuts:",
        "help_nav_move": "  UP / DOWN / k / j    : Scroll commands or categories",
        "help_nav_tab": "  TAB / LEFT / RIGHT   : Switch between Categories and Commands panels",
        "help_nav_search": "  /  or  s             : Enable live search filter",
        "help_nav_esc": "  ESC                  : Cancel search, reorder, or close dialogs",
        "help_actions_section": "Command & Category Actions:",
        "help_act_enter": "  ENTER                : Fill parameters and execute command",
        "help_act_e": "  e                    : Quick-edit command line before execution",
        "help_act_a": "  a                    : Add command (or new category in Categories panel)",
        "help_act_m": "  m                    : Edit command (or rename category in Categories panel)",
        "help_act_y": "  y                    : Clone selected command (ready to edit with 'm')",
        "help_act_d": "  d / DELETE           : Delete command (or delete category in Categories panel)",
        "help_act_space": "  SPACE                : Reorder command or category (UP/DOWN, then SPACE)",
        "help_act_l": "  l                    : Toggle interface language (EN / IT)",
        "help_act_c": "  c                    : Open JSON config file in nano",
        "help_act_help": "  ? / h                : Show this help screen",
        "help_act_q": "  q                    : Quit CMDHELPER",
        "help_ph_section": "Using Placeholders in Custom Commands:",
        "help_ph_1": "  Wrap parameters in braces, e.g.: rsync -avz {source} {destination}",
        "help_ph_2": "  When selected, CMDHELPER prompts you for each value!",
        "help_footer": "Press any key to return to CMDHELPER...",
        # TUI Main UI
        "tui_terminal_small": "Resize terminal (Minimum 50x12)",
        "tui_header_title": " CMDHELPER v{version} - Shell Command Helper [{lang}] ",
        "tui_search_prompt": " [Press '/' to search]",
        "tui_search_query": " [Search: '{query}']",
        "tui_search_active_prefix": " [SEARCH: ",
        "tui_panel_categories": "Categories",
        "tui_panel_categories_reorder": "Categories [REORDER]",
        "tui_panel_commands": "Commands ({count})",
        "tui_panel_commands_reorder": "Commands ({count}) [REORDER]",
        "tui_panel_detail": "Command Details",
        "tui_untitled": "Untitled",
        "tui_detail_title": "Title: ",
        "tui_detail_category": "Category: ",
        "tui_detail_syntax": "Command Syntax:",
        "tui_detail_desc": "Description:",
        "tui_detail_no_desc": "No description provided.",
        "tui_detail_params": "Placeholder Parameters:",
        "tui_detail_no_params": "(No parameters required)",
        "tui_detail_param_line": "• {{{name}}}: {desc} (def: '{default}')",
        "tui_detail_tags": "Tags: {tags}",
        "tui_no_commands": "No commands found.",
        "tui_footer_reorder_cat": "[UP/DN] Move category   [SPACE] Lock position   [ESC] Cancel",
        "tui_footer_reorder_cmd": "[UP/DN] Move item   [SPACE] Lock position   [ESC] Cancel reorder",
        "tui_footer_categories": "[A] New Cat.  [M] Rename  [D] Delete  [SPACE] Reorder  [L] Lang  [?] Help  [Q] Quit",
        "tui_footer_commands": "[ENTER] Run  [E] Edit  [A] New  [M] Modify  [Y] Clone  [D] Del  [SPACE] Reorder  [L] EN/IT  [?] Help  [Q] Quit",
        # TUI Status messages & dialogs
        "status_welcome": "Press ENTER to fill and run a command. Press '?' for help.",
        "status_search_active": "Search mode active. Type to filter. [ESC] to finish.",
        "status_search_done": "Search filter finished.",
        "status_search_applied": "Filter applied: '{query}'",
        "status_executed": "Executed: {cmd}",
        "status_cmd_added": "New command added successfully!",
        "status_cmd_updated": "Command updated successfully!",
        "status_cmd_cloned": "Cloned '{title}'! Press 'm' to edit it.",
        "status_clone_select_cmd_panel": "Switch to the Commands panel (TAB) to clone an item.",
        "status_cmd_deleted": "Command deleted.",
        "status_config_reloaded": "Config file reloaded: {path}",
        "status_lang_changed": "Language set: English",
        "modal_fast_edit_title": "Quick Edit Command",
        "modal_fast_edit_prompt": "Edit command to run:",
        "modal_del_cmd_title": "Confirm Deletion",
        "modal_del_cmd_prompt": "Delete '{title}'? Type 'yes' to confirm:",
        # Category CRUD dialogs & status
        "modal_add_cat_title": "New Category",
        "modal_add_cat_prompt": "New category name (e.g. Docker, Backup):",
        "status_cat_invalid": "Invalid category name.",
        "status_cat_exists": "A category named '{name}' already exists.",
        "status_cat_created": "Category '{name}' created successfully!",
        "status_cat_protected_rename": "System category '{name}' cannot be renamed.",
        "modal_rename_cat_title": "Rename Category",
        "modal_rename_cat_prompt": "New name for '{name}':",
        "status_cat_rename_exists": "Cannot rename: category '{name}' already exists.",
        "status_cat_renamed": "Category renamed to '{name}'.",
        "status_cat_protected_delete": "System category '{name}' cannot be deleted.",
        "modal_del_cat_title": "Delete Category: {name}",
        "modal_del_cat_empty_prompt": "Empty category. Type 'yes' to confirm deletion:",
        "modal_del_cat_nonempty_prompt": "{label_cmds}: type 'move' (to Custom) or 'delete' (all):",
        "count_one_cmd": "1 command",
        "count_many_cmds": "{count} commands",
        "status_cat_del_cancelled": "Category deletion cancelled.",
        "status_cat_deleted_empty": "Category '{name}' deleted.",
        "status_cat_deleted_all": "Category '{name}' and {label_cmds} deleted.",
        "status_cat_deleted_moved": "Category '{name}' deleted ({label_cmds} moved to Custom).",
        # Reorder status
        "status_reorder_need_2_cats": "At least 2 categories are required to reorder.",
        "status_reorder_cat_start": "Reordering '{name}': UP/DOWN to move, SPACE to lock, ESC to cancel.",
        "status_reorder_clear_search": "Clear the search filter before reordering items.",
        "status_reorder_need_2_cmds": "At least 2 commands in the group are required to reorder.",
        "status_reorder_cmd_start": "Reordering '{title}': UP/DOWN to move, SPACE to lock, ESC to cancel.",
        "status_reorder_cat_saved": "New category order saved!",
        "status_reorder_cmd_saved": "New command order saved!",
        "status_reorder_unchanged": "Position confirmed (no changes).",
        "status_reorder_cat_cancelled": "Category reorder cancelled.",
        "status_reorder_cmd_cancelled": "Reorder cancelled.",
    },
}


def t(key: str, /, **kwargs) -> str:
    """Translates key into the currently active language, formatting placeholders if provided."""
    return t_lang(get_language(), key, **kwargs)


def t_lang(lang: str, key: str, /, **kwargs) -> str:
    """Translates key into a specific language ('it' or 'en')."""
    active = normalize_language(lang) or "en"
    table = TRANSLATIONS.get(active, TRANSLATIONS["en"])
    text = table.get(key)
    if text is None:
        text = TRANSLATIONS["en"].get(key, key)
    if kwargs:
        return text.format(**kwargs)
    return text

