"""
Lightweight zero-dependency internationalization (i18n) module for CMDHELPER.
Supports Italian ('it'), English ('en'), French ('fr'), Spanish ('es'),
Portuguese ('pt'), and German ('de') with system locale auto-detection
and runtime language switching.
"""

import locale
import os
from typing import Dict, Optional

SUPPORTED_LANGUAGES = ("it", "en", "fr", "es", "pt", "de")

LANGUAGE_NAMES: Dict[str, str] = {
    "it": "Italiano",
    "en": "English",
    "fr": "Français",
    "es": "Español",
    "pt": "Português",
    "de": "Deutsch",
}

ALL_COMMANDS_LABELS: Dict[str, str] = {
    "it": "Tutti i comandi",
    "en": "All commands",
    "fr": "Toutes les commandes",
    "es": "Todos los comandos",
    "pt": "Todos os comandos",
    "de": "Alle Befehle",
}
ALL_COMMANDS_ALIASES = frozenset(ALL_COMMANDS_LABELS.values())

_current_lang: Optional[str] = None


def normalize_language(lang: Optional[str]) -> Optional[str]:
    """Normalizes a language code or locale string to a supported language code, or None."""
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
    """Detects preferred language from environment variables or system locale (defaults to 'en')."""
    for env_var in ("CMDHELPER_LANG", "LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        val = os.environ.get(env_var, "").strip()
        if not val:
            continue
        first = val.split(":")[0]
        norm = normalize_language(first)
        if norm:
            return norm
        # If an explicit non-empty locale is set (e.g. C, POSIX, ja_JP), default to English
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
    """Returns the currently active language code."""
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
    """Cycles active language through SUPPORTED_LANGUAGES and returns the new language."""
    curr = get_language()
    try:
        idx = SUPPORTED_LANGUAGES.index(curr)
    except ValueError:
        idx = 0
    new_lang = SUPPORTED_LANGUAGES[(idx + 1) % len(SUPPORTED_LANGUAGES)]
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
    """Returns True if cat is a system category ('Custom' or localized 'All commands')."""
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
        "cli_lang_help": "Lingua interfaccia (it, en, fr, es, pt, de; default: rilevata o salvata)",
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
        # TUI Modals - prompt_select_language
        "modal_lang_title": "Seleziona Lingua",
        "modal_lang_prompt": "Scegli la lingua dell'interfaccia:",
        "modal_lang_hint": "[SU/GIU] Naviga  [INVIO] Conferma  [ESC] Annulla",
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
        "help_act_l": "  l                    : Seleziona lingua interfaccia (IT/EN/FR/ES/PT/DE)",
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
        "tui_footer_commands": "[ENTER] Esegui  [E] Mod.  [A] Nuovo  [M] Modifica  [Y] Clona  [D] Elimina  [SPAZIO] Riordina  [L] Lingua  [?] Guida",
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
        "cli_lang_help": "Interface language (it, en, fr, es, pt, de; default: auto-detected or saved)",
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
        # TUI Modals - prompt_select_language
        "modal_lang_title": "Select Language",
        "modal_lang_prompt": "Choose the interface language:",
        "modal_lang_hint": "[UP/DN] Move  [ENTER] Confirm  [ESC] Cancel",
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
        "help_act_l": "  l                    : Select interface language (IT/EN/FR/ES/PT/DE)",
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
        "tui_footer_commands": "[ENTER] Run  [E] Edit  [A] New  [M] Modify  [Y] Clone  [D] Del  [SPACE] Reorder  [L] Lang  [?] Help  [Q] Quit",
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
    "fr": {
        # DB defaults
        "default_custom_title": "Commande personnalisée",
        "clone_suffix_word": "copie",
        "param_default_desc": "Valeur pour {name}",
        "param_label_fallback": "Paramètre {name}",
        "param_label_braces": "Paramètre {{{name}}}",
        # CLI
        "cli_desc": "CMDHELPER : Assistant interactif TUI/CLI de commandes shell pour Linux / SSH.",
        "cli_lang_help": "Langue de l'interface (it, en, fr, es, pt, de ; défaut : auto ou enregistrée)",
        "cli_subcommands_help": "Sous-commandes disponibles",
        "cli_search_help": "Rechercher des commandes en ligne de commande",
        "cli_search_query_help": "Terme de recherche",
        "cli_list_help": "Lister toutes les commandes enregistrées par catégorie",
        "cli_add_help": "Ajouter une nouvelle commande personnalisée",
        "cli_add_title_help": "Titre de la commande",
        "cli_add_cmd_help": "Modèle de commande shell (utilisez {param} pour les paramètres)",
        "cli_add_cat_help": "Catégorie de la commande",
        "cli_add_desc_help": "Description optionnelle",
        "cli_add_tags_help": "Tags séparés par des virgules",
        "cli_list_header": "CMDHELPER - Commandes enregistrées ({count} commandes dans {path})",
        "cli_search_header": "Résultats de recherche pour : '{query}' ({count} trouvés)",
        "cli_search_empty": "  Aucune commande correspondante trouvée.",
        "cli_add_success": "Commande ajoutée avec succès !",
        "cli_add_label_title": "  Titre :     {value}",
        "cli_add_label_cat": "  Catégorie : {value}",
        "cli_add_label_cmd": "  Commande :  {value}",
        # Runner
        "runner_exec_header": "[CMDHELPER] Exécution de la commande shell :",
        "runner_interrupted": "Exécution interrompue par l'utilisateur (Ctrl+C).",
        "runner_error": "Erreur lors de l'exécution : {error}",
        "runner_ok": "Commande terminée avec succès (Code de sortie : 0).",
        "runner_fail": "Commande terminée avec le code d'erreur : {code}.",
        "runner_cwd_changed": "Répertoire courant mis à jour : {path}",
        "runner_press_enter": "Appuyez sur ENTRÉE pour revenir à CMDHELPER...",
        # TUI Modals - prompt_input
        "modal_input_hint": "[ENTRÉE] Confirmer   [ÉCHAP] Annuler",
        # TUI Modals - prompt_select_language
        "modal_lang_title": "Choisir la langue",
        "modal_lang_prompt": "Sélectionnez la langue de l'interface :",
        "modal_lang_hint": "[H/B] Naviguer  [ENTRÉE] OK  [ÉCHAP] Annuler",
        # TUI Modals - prompt_parameter_values
        "modal_param_single_title": "Valeur pour {{{name}}}",
        "modal_params_title": "Saisie des paramètres : {title}",
        "modal_params_prompt": "Saisissez les valeurs pour chaque paramètre :",
        "modal_preview_label": "Aperçu :   ",
        "modal_params_hint": "[H/B] Naviguer  [ENTRÉE] Éditer  [C] Lancer  [E] Brut  [ÉCHAP] Annuler",
        "modal_raw_edit_title": "Éditer la commande finale",
        "modal_raw_edit_prompt": "Modifiez la commande avant exécution :",
        # TUI Modals - prompt_configure_params
        "modal_cfg_params_title": "Paramètres ({curr}/{total})",
        "modal_cfg_cmd_label": "Commande : ",
        "modal_cfg_default_prefix": "  Défaut : [",
        "modal_cfg_hint": "[H/B] Naviguer  [ENTRÉE] Défaut  [D] Desc  [S] Sauver  [ÉCHAP] Annuler",
        "modal_cfg_def_title": "Défaut pour {{{name}}}",
        "modal_cfg_def_prompt": "Valeur par défaut pour {{{name}}} (vide si aucune) :",
        "modal_cfg_desc_title": "Description pour {{{name}}}",
        "modal_cfg_desc_prompt": "Description optionnelle pour {{{name}}} :",
        # TUI Modals - prompt_add_edit_command
        "modal_edit_cmd_title": "Modifier la commande",
        "modal_add_cmd_title": "Ajouter une commande",
        "modal_step1_title": "1. Titre de la commande (ex. Sauvegarde dossier) :",
        "modal_step2_cat": "2. Catégorie (ex. Réseau, Archives, Custom) :",
        "modal_step3_cmd": "3. Syntaxe de la commande (utilisez {param}) :",
        "modal_step4_desc": "4. Description (optionnelle) :",
        "modal_step5_tags": "5. Tags séparés par des virgules (optionnel) :",
        # TUI Help Modal
        "help_title": "Aide & Raccourcis CMDHELPER",
        "help_nav_section": "Raccourcis de navigation :",
        "help_nav_move": "  HAUT / BAS / k / j   : Parcourir les commandes ou catégories",
        "help_nav_tab": "  TAB / GAUCHE / DROIT : Basculer entre Catégories et Commandes",
        "help_nav_search": "  /  ou  s             : Activer la recherche en temps réel",
        "help_nav_esc": "  ÉCHAP                : Annuler recherche, réordre ou fermer un menu",
        "help_actions_section": "Actions sur commandes et catégories :",
        "help_act_enter": "  ENTRÉE               : Remplir les paramètres et exécuter la commande",
        "help_act_e": "  e                    : Édition rapide de la commande avant exécution",
        "help_act_a": "  a                    : Ajouter commande (ou catégorie dans Catégories)",
        "help_act_m": "  m                    : Modifier commande (ou renommer dans Catégories)",
        "help_act_y": "  y                    : Cloner la commande sélectionnée (modifiable avec 'm')",
        "help_act_d": "  d / SUPPR            : Supprimer commande (ou catégorie dans Catégories)",
        "help_act_space": "  ESPACE               : Réorganiser commande ou catégorie (HAUT/BAS + ESPACE)",
        "help_act_l": "  l                    : Choisir la langue (IT/EN/FR/ES/PT/DE)",
        "help_act_c": "  c                    : Ouvrir le fichier JSON de config dans nano",
        "help_act_help": "  ? / h                : Afficher cet écran d'aide",
        "help_act_q": "  q                    : Quitter CMDHELPER",
        "help_ph_section": "Paramètres dynamiques dans vos commandes :",
        "help_ph_1": "  Entourez les variables d'accolades, ex. : rsync -avz {source} {dest}",
        "help_ph_2": "  À la sélection, CMDHELPER vous demandera chaque valeur !",
        "help_footer": "Appuyez sur une touche pour revenir à CMDHELPER...",
        # TUI Main UI
        "tui_terminal_small": "Redimensionnez le terminal (Minimum 50x12)",
        "tui_header_title": " CMDHELPER v{version} - Assistant Commandes Shell [{lang}] ",
        "tui_search_prompt": " [Tapez '/' pour chercher]",
        "tui_search_query": " [Filtre : '{query}']",
        "tui_search_active_prefix": " [RECHERCHE : ",
        "tui_panel_categories": "Catégories",
        "tui_panel_categories_reorder": "Catégories [RÉORDRE]",
        "tui_panel_commands": "Commandes ({count})",
        "tui_panel_commands_reorder": "Commandes ({count}) [RÉORDRE]",
        "tui_panel_detail": "Détails de la commande",
        "tui_untitled": "Sans titre",
        "tui_detail_title": "Titre : ",
        "tui_detail_category": "Catégorie : ",
        "tui_detail_syntax": "Syntaxe :",
        "tui_detail_desc": "Description :",
        "tui_detail_no_desc": "Aucune description fournie.",
        "tui_detail_params": "Paramètres :",
        "tui_detail_no_params": "(Aucun paramètre requis)",
        "tui_detail_param_line": "• {{{name}}} : {desc} (déf : '{default}')",
        "tui_detail_tags": "Tags : {tags}",
        "tui_no_commands": "Aucune commande trouvée.",
        "tui_footer_reorder_cat": "[H/B] Déplacer catégorie   [ESPACE] Fixer position   [ÉCHAP] Annuler",
        "tui_footer_reorder_cmd": "[H/B] Déplacer élément   [ESPACE] Fixer position   [ÉCHAP] Annuler",
        "tui_footer_categories": "[A] Nouv.Cat. [M] Renommer [D] Suppr. [ESPACE] Ordre [L] Langue [?] Aide [Q] Quitter",
        "tui_footer_commands": "[ENTRÉE] Lancer [E] Édit. [A] Nouv. [M] Modif. [Y] Cloner [D] Suppr. [ESPACE] Ordre [L] Langue",
        # TUI Status messages & dialogs
        "status_welcome": "Appuyez sur ENTRÉE pour exécuter une commande. Tapez '?' pour l'aide.",
        "status_search_active": "Mode recherche actif. Tapez pour filtrer. [ÉCHAP] pour terminer.",
        "status_search_done": "Filtre de recherche terminé.",
        "status_search_applied": "Filtre appliqué : '{query}'",
        "status_executed": "Exécuté : {cmd}",
        "status_cmd_added": "Nouvelle commande ajoutée avec succès !",
        "status_cmd_updated": "Commande mise à jour avec succès !",
        "status_cmd_cloned": "Cloné '{title}' ! Appuyez sur 'm' pour l'éditer.",
        "status_clone_select_cmd_panel": "Passez au panneau Commandes (TAB) pour cloner un élément.",
        "status_cmd_deleted": "Commande supprimée.",
        "status_config_reloaded": "Fichier de config rechargé : {path}",
        "status_lang_changed": "Langue définie : Français",
        "modal_fast_edit_title": "Édition rapide",
        "modal_fast_edit_prompt": "Modifiez la commande à exécuter :",
        "modal_del_cmd_title": "Confirmer la suppression",
        "modal_del_cmd_prompt": "Supprimer '{title}' ? Tapez 'oui' pour confirmer :",
        # Category CRUD dialogs & status
        "modal_add_cat_title": "Nouvelle catégorie",
        "modal_add_cat_prompt": "Nom de la nouvelle catégorie (ex. Docker, Backup) :",
        "status_cat_invalid": "Nom de catégorie invalide.",
        "status_cat_exists": "Une catégorie nommée '{name}' existe déjà.",
        "status_cat_created": "Catégorie '{name}' créée avec succès !",
        "status_cat_protected_rename": "La catégorie système '{name}' ne peut pas être renommée.",
        "modal_rename_cat_title": "Renommer la catégorie",
        "modal_rename_cat_prompt": "Nouveau nom pour '{name}' :",
        "status_cat_rename_exists": "Impossible de renommer : '{name}' existe déjà.",
        "status_cat_renamed": "Catégorie renommée en '{name}'.",
        "status_cat_protected_delete": "La catégorie système '{name}' ne peut pas être supprimée.",
        "modal_del_cat_title": "Supprimer catégorie : {name}",
        "modal_del_cat_empty_prompt": "Catégorie vide. Tapez 'oui' pour confirmer :",
        "modal_del_cat_nonempty_prompt": "{label_cmds} : tapez 'deplacer' (Custom) ou 'supprimer' (tout) :",
        "count_one_cmd": "1 commande",
        "count_many_cmds": "{count} commandes",
        "status_cat_del_cancelled": "Suppression de catégorie annulée.",
        "status_cat_deleted_empty": "Catégorie '{name}' supprimée.",
        "status_cat_deleted_all": "Catégorie '{name}' et {label_cmds} supprimées.",
        "status_cat_deleted_moved": "Catégorie '{name}' supprimée ({label_cmds} déplacées vers Custom).",
        # Reorder status
        "status_reorder_need_2_cats": "Au moins 2 catégories sont requises pour réorganiser.",
        "status_reorder_cat_start": "Réordre '{name}' : HAUT/BAS déplacer, ESPACE fixer, ÉCHAP annuler.",
        "status_reorder_clear_search": "Effacez le filtre de recherche avant de réorganiser.",
        "status_reorder_need_2_cmds": "Au moins 2 commandes dans le groupe sont requises.",
        "status_reorder_cmd_start": "Réordre '{title}' : HAUT/BAS déplacer, ESPACE fixer, ÉCHAP annuler.",
        "status_reorder_cat_saved": "Nouvel ordre des catégories enregistré !",
        "status_reorder_cmd_saved": "Nouvel ordre des commandes enregistré !",
        "status_reorder_unchanged": "Position confirmée (aucun changement).",
        "status_reorder_cat_cancelled": "Réorganisation des catégories annulée.",
        "status_reorder_cmd_cancelled": "Réorganisation annulée.",
    },
    "es": {
        # DB defaults
        "default_custom_title": "Comando personalizado",
        "clone_suffix_word": "copia",
        "param_default_desc": "Valor para {name}",
        "param_label_fallback": "Parámetro {name}",
        "param_label_braces": "Parámetro {{{name}}}",
        # CLI
        "cli_desc": "CMDHELPER: Asistente interactivo TUI/CLI de comandos shell para Linux / SSH.",
        "cli_lang_help": "Idioma de la interfaz (it, en, fr, es, pt, de; por defecto: auto o guardado)",
        "cli_subcommands_help": "Subcomandos disponibles",
        "cli_search_help": "Buscar comandos desde la línea de comandos",
        "cli_search_query_help": "Término de búsqueda",
        "cli_list_help": "Listar todos los comandos guardados por categoría",
        "cli_add_help": "Añadir un nuevo comando personalizado",
        "cli_add_title_help": "Título del comando",
        "cli_add_cmd_help": "Plantilla del comando shell (usa {param} para parámetros)",
        "cli_add_cat_help": "Categoría del comando",
        "cli_add_desc_help": "Descripción opcional",
        "cli_add_tags_help": "Etiquetas separadas por comas",
        "cli_list_header": "CMDHELPER - Comandos guardados ({count} comandos en {path})",
        "cli_search_header": "Resultados de búsqueda para: '{query}' ({count} encontrados)",
        "cli_search_empty": "  No se encontraron comandos coincidentes.",
        "cli_add_success": "¡Comando añadido con éxito!",
        "cli_add_label_title": "  Título:    {value}",
        "cli_add_label_cat": "  Categoría: {value}",
        "cli_add_label_cmd": "  Comando:   {value}",
        # Runner
        "runner_exec_header": "[CMDHELPER] Ejecutando comando shell:",
        "runner_interrupted": "Ejecución interrumpida por el usuario (Ctrl+C).",
        "runner_error": "Error durante la ejecución: {error}",
        "runner_ok": "Comando completado con éxito (Código de salida: 0).",
        "runner_fail": "Comando finalizado con código de error: {code}.",
        "runner_cwd_changed": "Directorio actual actualizado: {path}",
        "runner_press_enter": "Pulse ENTER para volver a CMDHELPER...",
        # TUI Modals - prompt_input
        "modal_input_hint": "[ENTER] Confirmar   [ESC] Cancelar",
        # TUI Modals - prompt_select_language
        "modal_lang_title": "Seleccionar idioma",
        "modal_lang_prompt": "Elige el idioma de la interfaz:",
        "modal_lang_hint": "[ARR/AB] Mover  [ENTER] OK  [ESC] Cancelar",
        # TUI Modals - prompt_parameter_values
        "modal_param_single_title": "Valor para {{{name}}}",
        "modal_params_title": "Completar parámetros: {title}",
        "modal_params_prompt": "Introduce los valores para cada parámetro:",
        "modal_preview_label": "Vista:     ",
        "modal_params_hint": "[ARR/AB] Mover  [ENTER] Editar  [C] Ejecutar  [E] Raw  [ESC] Cancelar",
        "modal_raw_edit_title": "Editar comando final",
        "modal_raw_edit_prompt": "Modifica el comando antes de ejecutarlo:",
        # TUI Modals - prompt_configure_params
        "modal_cfg_params_title": "Parámetros ({curr}/{total})",
        "modal_cfg_cmd_label": "Comando: ",
        "modal_cfg_default_prefix": "  Defecto: [",
        "modal_cfg_hint": "[ARR/AB] Mover  [ENTER] Defecto  [D] Desc  [S] Guardar  [ESC] Cancelar",
        "modal_cfg_def_title": "Defecto para {{{name}}}",
        "modal_cfg_def_prompt": "Valor por defecto para {{{name}}} (vacío si ninguno):",
        "modal_cfg_desc_title": "Descripción para {{{name}}}",
        "modal_cfg_desc_prompt": "Descripción opcional para {{{name}}}:",
        # TUI Modals - prompt_add_edit_command
        "modal_edit_cmd_title": "Editar comando",
        "modal_add_cmd_title": "Añadir nuevo comando",
        "modal_step1_title": "1. Título del comando (ej. Copia de carpeta):",
        "modal_step2_cat": "2. Categoría (ej. Red, Archivos, Custom):",
        "modal_step3_cmd": "3. Sintaxis del comando (usa {param} para parámetros):",
        "modal_step4_desc": "4. Descripción (opcional):",
        "modal_step5_tags": "5. Etiquetas separadas por comas (opcional):",
        # TUI Help Modal
        "help_title": "Ayuda y Atajos de CMDHELPER",
        "help_nav_section": "Atajos de navegación:",
        "help_nav_move": "  ARRIBA / ABAJO / k/j : Desplazarse por comandos o categorías",
        "help_nav_tab": "  TAB / IZQ / DER      : Cambiar entre panel Categorías y Comandos",
        "help_nav_search": "  /  o  s              : Activar búsqueda en tiempo real",
        "help_nav_esc": "  ESC                  : Cancelar búsqueda, reorden o cerrar menús",
        "help_actions_section": "Acciones sobre comandos y categorías:",
        "help_act_enter": "  ENTER                : Rellenar parámetros y ejecutar comando",
        "help_act_e": "  e                    : Edición rápida del comando antes de ejecutar",
        "help_act_a": "  a                    : Añadir comando (o categoría en Categorías)",
        "help_act_m": "  m                    : Editar comando (o renombrar en Categorías)",
        "help_act_y": "  y                    : Clonar el comando seleccionado (editable con 'm')",
        "help_act_d": "  d / SUPR             : Eliminar comando (o categoría en Categorías)",
        "help_act_space": "  ESPACIO              : Reordenar comando o categoría (ARR/AB + ESPACIO)",
        "help_act_l": "  l                    : Cambiar idioma (IT/EN/FR/ES/PT/DE)",
        "help_act_c": "  c                    : Abrir el archivo JSON de config en nano",
        "help_act_help": "  ? / h                : Mostrar esta pantalla de ayuda",
        "help_act_q": "  q                    : Salir de CMDHELPER",
        "help_ph_section": "Uso de parámetros en comandos personalizados:",
        "help_ph_1": "  Escribe parámetros entre llaves, ej.: rsync -avz {origen} {destino}",
        "help_ph_2": "  ¡Al seleccionar el comando, CMDHELPER te pedirá cada valor!",
        "help_footer": "Pulsa cualquier tecla para volver a CMDHELPER...",
        # TUI Main UI
        "tui_terminal_small": "Redimensiona el terminal (Mínimo 50x12)",
        "tui_header_title": " CMDHELPER v{version} - Asistente Comandos Shell [{lang}] ",
        "tui_search_prompt": " [Pulsa '/' para buscar]",
        "tui_search_query": " [Buscar: '{query}']",
        "tui_search_active_prefix": " [BUSCAR: ",
        "tui_panel_categories": "Categorías",
        "tui_panel_categories_reorder": "Categorías [REORDEN]",
        "tui_panel_commands": "Comandos ({count})",
        "tui_panel_commands_reorder": "Comandos ({count}) [REORDEN]",
        "tui_panel_detail": "Detalle del comando",
        "tui_untitled": "Sin título",
        "tui_detail_title": "Título: ",
        "tui_detail_category": "Categoría: ",
        "tui_detail_syntax": "Sintaxis del comando:",
        "tui_detail_desc": "Descripción:",
        "tui_detail_no_desc": "Sin descripción.",
        "tui_detail_params": "Parámetros:",
        "tui_detail_no_params": "(No se requieren parámetros)",
        "tui_detail_param_line": "• {{{name}}}: {desc} (def: '{default}')",
        "tui_detail_tags": "Etiquetas: {tags}",
        "tui_no_commands": "No se encontraron comandos.",
        "tui_footer_reorder_cat": "[ARR/AB] Mover categoría   [ESPACIO] Fijar posición   [ESC] Cancelar",
        "tui_footer_reorder_cmd": "[ARR/AB] Mover elemento   [ESPACIO] Fijar posición   [ESC] Cancelar",
        "tui_footer_categories": "[A] Nueva Cat. [M] Renombrar [D] Elim. [ESPACIO] Orden [L] Idioma [?] Ayuda [Q] Salir",
        "tui_footer_commands": "[ENTER] Ejec. [E] Edit. [A] Nuevo [M] Modif. [Y] Clonar [D] Elim. [ESPACIO] Orden [L] Idioma",
        # TUI Status messages & dialogs
        "status_welcome": "Pulsa ENTER para rellenar y ejecutar un comando. Pulsa '?' para ayuda.",
        "status_search_active": "Modo búsqueda activo. Escribe para filtrar. [ESC] para salir.",
        "status_search_done": "Filtro de búsqueda finalizado.",
        "status_search_applied": "Filtro aplicado: '{query}'",
        "status_executed": "Ejecutado: {cmd}",
        "status_cmd_added": "¡Nuevo comando añadido con éxito!",
        "status_cmd_updated": "¡Comando actualizado con éxito!",
        "status_cmd_cloned": "¡Clonado '{title}'! Pulsa 'm' para editarlo.",
        "status_clone_select_cmd_panel": "Pasa al panel Comandos (TAB) para clonar un elemento.",
        "status_cmd_deleted": "Comando eliminado.",
        "status_config_reloaded": "Archivo de config recargado: {path}",
        "status_lang_changed": "Idioma configurado: Español",
        "modal_fast_edit_title": "Edición rápida",
        "modal_fast_edit_prompt": "Edita el comando antes de ejecutarlo:",
        "modal_del_cmd_title": "Confirmar eliminación",
        "modal_del_cmd_prompt": "¿Eliminar '{title}'? Escribe 'si' para confirmar:",
        # Category CRUD dialogs & status
        "modal_add_cat_title": "Nueva categoría",
        "modal_add_cat_prompt": "Nombre de la nueva categoría (ej. Docker, Backup):",
        "status_cat_invalid": "Nombre de categoría no válido.",
        "status_cat_exists": "Ya existe una categoría llamada '{name}'.",
        "status_cat_created": "¡Categoría '{name}' creada con éxito!",
        "status_cat_protected_rename": "La categoría del sistema '{name}' no se puede renombrar.",
        "modal_rename_cat_title": "Renombrar categoría",
        "modal_rename_cat_prompt": "Nuevo nombre para '{name}':",
        "status_cat_rename_exists": "No se puede renombrar: ya existe '{name}'.",
        "status_cat_renamed": "Categoría renombrada a '{name}'.",
        "status_cat_protected_delete": "La categoría del sistema '{name}' no se puede eliminar.",
        "modal_del_cat_title": "Eliminar categoría: {name}",
        "modal_del_cat_empty_prompt": "Categoría vacía. Escribe 'si' para confirmar:",
        "modal_del_cat_nonempty_prompt": "{label_cmds}: escribe 'mover' (a Custom) o 'eliminar' (todo):",
        "count_one_cmd": "1 comando",
        "count_many_cmds": "{count} comandos",
        "status_cat_del_cancelled": "Eliminación de categoría cancelada.",
        "status_cat_deleted_empty": "Categoría '{name}' eliminada.",
        "status_cat_deleted_all": "Categoría '{name}' y {label_cmds} eliminados.",
        "status_cat_deleted_moved": "Categoría '{name}' eliminada ({label_cmds} movidos a Custom).",
        # Reorder status
        "status_reorder_need_2_cats": "Se necesitan al menos 2 categorías para reordenar.",
        "status_reorder_cat_start": "Reordenando '{name}': ARR/AB mover, ESPACIO fijar, ESC cancelar.",
        "status_reorder_clear_search": "Borra el filtro de búsqueda antes de reordenar.",
        "status_reorder_need_2_cmds": "Se necesitan al menos 2 comandos en el grupo para reordenar.",
        "status_reorder_cmd_start": "Reordenando '{title}': ARR/AB mover, ESPACIO fijar, ESC cancelar.",
        "status_reorder_cat_saved": "¡Nuevo orden de categorías guardado!",
        "status_reorder_cmd_saved": "¡Nuevo orden de comandos guardado!",
        "status_reorder_unchanged": "Posición confirmada (sin cambios).",
        "status_reorder_cat_cancelled": "Reordenación de categorías cancelada.",
        "status_reorder_cmd_cancelled": "Reordenación cancelada.",
    },
    "pt": {
        # DB defaults
        "default_custom_title": "Comando personalizado",
        "clone_suffix_word": "cópia",
        "param_default_desc": "Valor para {name}",
        "param_label_fallback": "Parâmetro {name}",
        "param_label_braces": "Parâmetro {{{name}}}",
        # CLI
        "cli_desc": "CMDHELPER: Assistente interativo TUI/CLI de comandos shell para Linux / SSH.",
        "cli_lang_help": "Idioma da interface (it, en, fr, es, pt, de; padrão: auto ou salvo)",
        "cli_subcommands_help": "Subcomandos disponíveis",
        "cli_search_help": "Pesquisar comandos pela linha de comando",
        "cli_search_query_help": "Termo de pesquisa",
        "cli_list_help": "Listar todos os comandos salvos por categoria",
        "cli_add_help": "Adicionar um novo comando personalizado",
        "cli_add_title_help": "Título do comando",
        "cli_add_cmd_help": "Modelo do comando shell (use {param} para parâmetros)",
        "cli_add_cat_help": "Categoria do comando",
        "cli_add_desc_help": "Descrição opcional",
        "cli_add_tags_help": "Tags separadas por vírgula",
        "cli_list_header": "CMDHELPER - Comandos salvos ({count} comandos em {path})",
        "cli_search_header": "Resultados da busca por: '{query}' ({count} encontrados)",
        "cli_search_empty": "  Nenhum comando correspondente encontrado.",
        "cli_add_success": "Comando adicionado com sucesso!",
        "cli_add_label_title": "  Título:    {value}",
        "cli_add_label_cat": "  Categoria: {value}",
        "cli_add_label_cmd": "  Comando:   {value}",
        # Runner
        "runner_exec_header": "[CMDHELPER] Executando comando shell:",
        "runner_interrupted": "Execução interrompida pelo usuário (Ctrl+C).",
        "runner_error": "Erro durante a execução: {error}",
        "runner_ok": "Comando concluído com sucesso (Código de saída: 0).",
        "runner_fail": "Comando finalizado com código de erro: {code}.",
        "runner_cwd_changed": "Diretório atual atualizado: {path}",
        "runner_press_enter": "Pressione ENTER para voltar ao CMDHELPER...",
        # TUI Modals - prompt_input
        "modal_input_hint": "[ENTER] Confirmar   [ESC] Cancelar",
        # TUI Modals - prompt_select_language
        "modal_lang_title": "Selecionar idioma",
        "modal_lang_prompt": "Escolha o idioma da interface:",
        "modal_lang_hint": "[CIMA/BAIXO] Mover  [ENTER] OK  [ESC] Cancelar",
        # TUI Modals - prompt_parameter_values
        "modal_param_single_title": "Valor para {{{name}}}",
        "modal_params_title": "Preencher parâmetros: {title}",
        "modal_params_prompt": "Digite os valores para cada parâmetro:",
        "modal_preview_label": "Prévia:    ",
        "modal_params_hint": "[S/D] Navegar  [ENTER] Editar  [C] Executar  [E] Raw  [ESC] Cancelar",
        "modal_raw_edit_title": "Editar comando final",
        "modal_raw_edit_prompt": "Edite o comando antes de executar:",
        # TUI Modals - prompt_configure_params
        "modal_cfg_params_title": "Parâmetros ({curr}/{total})",
        "modal_cfg_cmd_label": "Comando: ",
        "modal_cfg_default_prefix": "  Padrão:  [",
        "modal_cfg_hint": "[S/D] Navegar  [ENTER] Padrão  [D] Desc  [S] Salvar  [ESC] Cancelar",
        "modal_cfg_def_title": "Padrão para {{{name}}}",
        "modal_cfg_def_prompt": "Valor padrão para {{{name}}} (vazio se nenhum):",
        "modal_cfg_desc_title": "Descrição para {{{name}}}",
        "modal_cfg_desc_prompt": "Descrição opcional para {{{name}}}:",
        # TUI Modals - prompt_add_edit_command
        "modal_edit_cmd_title": "Editar comando",
        "modal_add_cmd_title": "Adicionar novo comando",
        "modal_step1_title": "1. Título do comando (ex. Backup de pasta):",
        "modal_step2_cat": "2. Categoria (ex. Rede, Arquivos, Custom):",
        "modal_step3_cmd": "3. Sintaxe do comando (use {param} para parâmetros):",
        "modal_step4_desc": "4. Descrição (opcional):",
        "modal_step5_tags": "5. Tags separadas por vírgula (opcional):",
        # TUI Help Modal
        "help_title": "Ajuda e Atalhos do CMDHELPER",
        "help_nav_section": "Atalhos de navegação:",
        "help_nav_move": "  CIMA / BAIXO / k / j : Percorrer comandos ou categorias",
        "help_nav_tab": "  TAB / ESQ / DIR      : Alternar entre Categorias e Comandos",
        "help_nav_search": "  /  ou  s             : Ativar pesquisa em tempo real",
        "help_nav_esc": "  ESC                  : Cancelar busca, reordenação ou fechar menus",
        "help_actions_section": "Ações em comandos e categorias:",
        "help_act_enter": "  ENTER                : Preencher parâmetros e executar comando",
        "help_act_e": "  e                    : Edição rápida do comando antes de executar",
        "help_act_a": "  a                    : Adicionar comando (ou categoria em Categorias)",
        "help_act_m": "  m                    : Editar comando (ou renomear em Categorias)",
        "help_act_y": "  y                    : Clonar o comando selecionado (editável com 'm')",
        "help_act_d": "  d / DELETE           : Excluir comando (ou categoria em Categorias)",
        "help_act_space": "  ESPAÇO               : Reordenar comando ou categoria (CIMA/BAIXO + ESPAÇO)",
        "help_act_l": "  l                    : Selecionar idioma (IT/EN/FR/ES/PT/DE)",
        "help_act_c": "  c                    : Abrir o arquivo JSON de config no nano",
        "help_act_help": "  ? / h                : Mostrar esta tela de ajuda",
        "help_act_q": "  q                    : Sair do CMDHELPER",
        "help_ph_section": "Uso de parâmetros em comandos personalizados:",
        "help_ph_1": "  Envolva parâmetros em chaves, ex.: rsync -avz {origem} {destino}",
        "help_ph_2": "  Ao selecionar o comando, o CMDHELPER pedirá cada valor!",
        "help_footer": "Pressione qualquer tecla para voltar ao CMDHELPER...",
        # TUI Main UI
        "tui_terminal_small": "Redimensione o terminal (Mínimo 50x12)",
        "tui_header_title": " CMDHELPER v{version} - Assistente Comandos Shell [{lang}] ",
        "tui_search_prompt": " [Pressione '/' para buscar]",
        "tui_search_query": " [Busca: '{query}']",
        "tui_search_active_prefix": " [BUSCA: ",
        "tui_panel_categories": "Categorias",
        "tui_panel_categories_reorder": "Categorias [REORDENAR]",
        "tui_panel_commands": "Comandos ({count})",
        "tui_panel_commands_reorder": "Comandos ({count}) [REORDENAR]",
        "tui_panel_detail": "Detalhes do comando",
        "tui_untitled": "Sem título",
        "tui_detail_title": "Título: ",
        "tui_detail_category": "Categoria: ",
        "tui_detail_syntax": "Sintaxe do comando:",
        "tui_detail_desc": "Descrição:",
        "tui_detail_no_desc": "Nenhuma descrição fornecida.",
        "tui_detail_params": "Parâmetros:",
        "tui_detail_no_params": "(Nenhum parâmetro obrigatório)",
        "tui_detail_param_line": "• {{{name}}}: {desc} (padrão: '{default}')",
        "tui_detail_tags": "Tags: {tags}",
        "tui_no_commands": "Nenhum comando encontrado.",
        "tui_footer_reorder_cat": "[CIMA/BAIXO] Mover categoria  [ESPAÇO] Fixar  [ESC] Cancelar",
        "tui_footer_reorder_cmd": "[CIMA/BAIXO] Mover item  [ESPAÇO] Fixar posição  [ESC] Cancelar",
        "tui_footer_categories": "[A] Nova Cat. [M] Renomear [D] Excl. [ESPAÇO] Ordem [L] Idioma [?] Ajuda [Q] Sair",
        "tui_footer_commands": "[ENTER] Exec. [E] Edit. [A] Novo [M] Modif. [Y] Clonar [D] Excl. [ESPAÇO] Ordem [L] Idioma",
        # TUI Status messages & dialogs
        "status_welcome": "Pressione ENTER para preencher e executar. Pressione '?' para ajuda.",
        "status_search_active": "Modo busca ativo. Digite para filtrar. [ESC] para sair.",
        "status_search_done": "Filtro de pesquisa encerrado.",
        "status_search_applied": "Filtro aplicado: '{query}'",
        "status_executed": "Executado: {cmd}",
        "status_cmd_added": "Novo comando adicionado com sucesso!",
        "status_cmd_updated": "Comando atualizado com sucesso!",
        "status_cmd_cloned": "Clonado '{title}'! Pressione 'm' para editar.",
        "status_clone_select_cmd_panel": "Vá para o painel Comandos (TAB) para clonar um item.",
        "status_cmd_deleted": "Comando excluído.",
        "status_config_reloaded": "Arquivo de config recarregado: {path}",
        "status_lang_changed": "Idioma definido: Português",
        "modal_fast_edit_title": "Edição rápida",
        "modal_fast_edit_prompt": "Edite o comando antes de executar:",
        "modal_del_cmd_title": "Confirmar exclusão",
        "modal_del_cmd_prompt": "Excluir '{title}'? Digite 'sim' para confirmar:",
        # Category CRUD dialogs & status
        "modal_add_cat_title": "Nova categoria",
        "modal_add_cat_prompt": "Nome da nova categoria (ex. Docker, Backup):",
        "status_cat_invalid": "Nome de categoria inválido.",
        "status_cat_exists": "Já existe uma categoria chamada '{name}'.",
        "status_cat_created": "Categoria '{name}' criada com sucesso!",
        "status_cat_protected_rename": "A categoria do sistema '{name}' não pode ser renomeada.",
        "modal_rename_cat_title": "Renomear categoria",
        "modal_rename_cat_prompt": "Novo nome para '{name}':",
        "status_cat_rename_exists": "Não foi possível renomear: '{name}' já existe.",
        "status_cat_renamed": "Categoria renomeada para '{name}'.",
        "status_cat_protected_delete": "A categoria do sistema '{name}' não pode ser excluída.",
        "modal_del_cat_title": "Excluir categoria: {name}",
        "modal_del_cat_empty_prompt": "Categoria vazia. Digite 'sim' para confirmar:",
        "modal_del_cat_nonempty_prompt": "{label_cmds}: digite 'mover' (p/ Custom) ou 'apagar' (tudo):",
        "count_one_cmd": "1 comando",
        "count_many_cmds": "{count} comandos",
        "status_cat_del_cancelled": "Exclusão de categoria cancelada.",
        "status_cat_deleted_empty": "Categoria '{name}' excluída.",
        "status_cat_deleted_all": "Categoria '{name}' e {label_cmds} excluídos.",
        "status_cat_deleted_moved": "Categoria '{name}' excluída ({label_cmds} movidos para Custom).",
        # Reorder status
        "status_reorder_need_2_cats": "São necessárias pelo menos 2 categorias para reordenar.",
        "status_reorder_cat_start": "Reordenando '{name}': CIMA/BAIXO mover, ESPAÇO fixar, ESC cancelar.",
        "status_reorder_clear_search": "Limpe o filtro de pesquisa antes de reordenar.",
        "status_reorder_need_2_cmds": "São necessários pelo menos 2 comandos no grupo para reordenar.",
        "status_reorder_cmd_start": "Reordenando '{title}': CIMA/BAIXO mover, ESPAÇO fixar, ESC cancelar.",
        "status_reorder_cat_saved": "Nova ordem das categorias salva!",
        "status_reorder_cmd_saved": "Nova ordem dos comandos salva!",
        "status_reorder_unchanged": "Posição confirmada (sem alterações).",
        "status_reorder_cat_cancelled": "Reordenação de categorias cancelada.",
        "status_reorder_cmd_cancelled": "Reordenação cancelada.",
    },
    "de": {
        # DB defaults
        "default_custom_title": "Eigener Befehl",
        "clone_suffix_word": "Kopie",
        "param_default_desc": "Wert für {name}",
        "param_label_fallback": "Parameter {name}",
        "param_label_braces": "Parameter {{{name}}}",
        # CLI
        "cli_desc": "CMDHELPER: Interaktiver TUI/CLI-Shell-Befehlsassistent für Linux / SSH.",
        "cli_lang_help": "Sprache der Oberfläche (it, en, fr, es, pt, de; Standard: Auto/gespeichert)",
        "cli_subcommands_help": "Verfügbare Unterbefehle",
        "cli_search_help": "Befehle über die Kommandozeile suchen",
        "cli_search_query_help": "Suchbegriff",
        "cli_list_help": "Alle gespeicherten Befehle nach Kategorie auflisten",
        "cli_add_help": "Einen neuen benutzerdefinierten Befehl hinzufügen",
        "cli_add_title_help": "Titel des Befehls",
        "cli_add_cmd_help": "Shell-Befehlsvorlage ({param} für Platzhalter nutzen)",
        "cli_add_cat_help": "Kategorie des Befehls",
        "cli_add_desc_help": "Optionale Beschreibung",
        "cli_add_tags_help": "Kommagetrennte Tags",
        "cli_list_header": "CMDHELPER - Gespeicherte Befehle ({count} Befehle in {path})",
        "cli_search_header": "Suchergebnisse für: '{query}' ({count} gefunden)",
        "cli_search_empty": "  Keine passenden Befehle gefunden.",
        "cli_add_success": "Befehl erfolgreich hinzugefügt!",
        "cli_add_label_title": "  Titel:     {value}",
        "cli_add_label_cat": "  Kategorie: {value}",
        "cli_add_label_cmd": "  Befehl:    {value}",
        # Runner
        "runner_exec_header": "[CMDHELPER] Shell-Befehl wird ausgeführt:",
        "runner_interrupted": "Ausführung vom Benutzer unterbrochen (Strg+C).",
        "runner_error": "Fehler bei der Ausführung: {error}",
        "runner_ok": "Befehl erfolgreich abgeschlossen (Exit-Code: 0).",
        "runner_fail": "Befehl mit Fehlercode beendet: {code}.",
        "runner_cwd_changed": "Arbeitsverzeichnis gewechselt zu: {path}",
        "runner_press_enter": "ENTER drücken, um zu CMDHELPER zurückzukehren...",
        # TUI Modals - prompt_input
        "modal_input_hint": "[ENTER] Bestätigen   [ESC] Abbrechen",
        # TUI Modals - prompt_select_language
        "modal_lang_title": "Sprache wählen",
        "modal_lang_prompt": "Wähle die Sprache der Oberfläche:",
        "modal_lang_hint": "[HOCH/RUNTER] Wahl  [ENTER] OK  [ESC] Abbruch",
        # TUI Modals - prompt_parameter_values
        "modal_param_single_title": "Wert für {{{name}}}",
        "modal_params_title": "Parameter ausfüllen: {title}",
        "modal_params_prompt": "Gib Werte für jeden Parameter ein:",
        "modal_preview_label": "Vorschau:  ",
        "modal_params_hint": "[H/R] Wahl  [ENTER] Bearbeiten  [C] Starten  [E] Raw  [ESC] Abbruch",
        "modal_raw_edit_title": "Endbefehl bearbeiten",
        "modal_raw_edit_prompt": "Befehl vor der Ausführung bearbeiten:",
        # TUI Modals - prompt_configure_params
        "modal_cfg_params_title": "Platzhalter-Parameter ({curr}/{total})",
        "modal_cfg_cmd_label": "Befehl:  ",
        "modal_cfg_default_prefix": "  Standard: [",
        "modal_cfg_hint": "[H/R] Wahl  [ENTER] Standard  [D] Beschr.  [S] Speichern  [ESC] Abbr.",
        "modal_cfg_def_title": "Standard für {{{name}}}",
        "modal_cfg_def_prompt": "Standardwert für {{{name}}} (leer lassen für keinen):",
        "modal_cfg_desc_title": "Beschreibung für {{{name}}}",
        "modal_cfg_desc_prompt": "Optionale Beschreibung für {{{name}}}:",
        # TUI Modals - prompt_add_edit_command
        "modal_edit_cmd_title": "Befehl bearbeiten",
        "modal_add_cmd_title": "Neuen Befehl hinzufügen",
        "modal_step1_title": "1. Titel des Befehls (z.B. Ordner-Backup):",
        "modal_step2_cat": "2. Kategorie (z.B. Netzwerk, Archive, Custom):",
        "modal_step3_cmd": "3. Befehlssyntax ({param} für Platzhalter nutzen):",
        "modal_step4_desc": "4. Beschreibung (optional):",
        "modal_step5_tags": "5. Kommagetrennte Tags (optional):",
        # TUI Help Modal
        "help_title": "CMDHELPER Hilfe & Tastenkürzel",
        "help_nav_section": "Navigation:",
        "help_nav_move": "  HOCH / RUNTER / k/j  : Durch Befehle oder Kategorien blättern",
        "help_nav_tab": "  TAB / LINKS / RECHTS : Zwischen Kategorien und Befehlen wechseln",
        "help_nav_search": "  /  oder  s           : Live-Suchfilter aktivieren",
        "help_nav_esc": "  ESC                  : Suche/Sortierung abbrechen oder Dialog schließen",
        "help_actions_section": "Aktionen für Befehle & Kategorien:",
        "help_act_enter": "  ENTER                : Parameter ausfüllen und Befehl ausführen",
        "help_act_e": "  e                    : Befehlszeile vor Ausführung schnell bearbeiten",
        "help_act_a": "  a                    : Befehl hinzufügen (oder Kategorie im Kategoriefeld)",
        "help_act_m": "  m                    : Befehl bearbeiten (oder Kategorie umbenennen)",
        "help_act_y": "  y                    : Gewählten Befehl klonen (danach mit 'm' ändern)",
        "help_act_d": "  d / ENTF             : Befehl löschen (oder Kategorie im Kategoriefeld)",
        "help_act_space": "  LEERTASTE            : Befehl/Kategorie sortieren (H/R + LEERTASTE)",
        "help_act_l": "  l                    : Sprache wählen (IT/EN/FR/ES/PT/DE)",
        "help_act_c": "  c                    : JSON-Konfigurationsdatei in nano öffnen",
        "help_act_help": "  ? / h                : Diesen Hilfebildschirm anzeigen",
        "help_act_q": "  q                    : CMDHELPER beenden",
        "help_ph_section": "Platzhalter in eigenen Befehlen:",
        "help_ph_1": "  Parameter in geschweifte Klammern setzen, z.B.: rsync -avz {quelle} {ziel}",
        "help_ph_2": "  Bei der Auswahl fragt CMDHELPER jeden Wert automatisch ab!",
        "help_footer": "Beliebige Taste drücken, um zu CMDHELPER zurückzukehren...",
        # TUI Main UI
        "tui_terminal_small": "Terminal vergrößern (Minimum 50x12)",
        "tui_header_title": " CMDHELPER v{version} - Shell-Befehlshelfer [{lang}] ",
        "tui_search_prompt": " ['/' zum Suchen drücken]",
        "tui_search_query": " [Suche: '{query}']",
        "tui_search_active_prefix": " [SUCHE: ",
        "tui_panel_categories": "Kategorien",
        "tui_panel_categories_reorder": "Kategorien [SORTIEREN]",
        "tui_panel_commands": "Befehle ({count})",
        "tui_panel_commands_reorder": "Befehle ({count}) [SORTIEREN]",
        "tui_panel_detail": "Befehlsdetails",
        "tui_untitled": "Ohne Titel",
        "tui_detail_title": "Titel: ",
        "tui_detail_category": "Kategorie: ",
        "tui_detail_syntax": "Befehlssyntax:",
        "tui_detail_desc": "Beschreibung:",
        "tui_detail_no_desc": "Keine Beschreibung vorhanden.",
        "tui_detail_params": "Platzhalter-Parameter:",
        "tui_detail_no_params": "(Keine Parameter erforderlich)",
        "tui_detail_param_line": "• {{{name}}}: {desc} (Std: '{default}')",
        "tui_detail_tags": "Tags: {tags}",
        "tui_no_commands": "Keine Befehle gefunden.",
        "tui_footer_reorder_cat": "[HOCH/RUNTER] Kategorie schieben  [LEERTASTE] Fixieren  [ESC] Abbruch",
        "tui_footer_reorder_cmd": "[HOCH/RUNTER] Eintrag schieben  [LEERTASTE] Fixieren  [ESC] Abbruch",
        "tui_footer_categories": "[A] Neue Kat. [M] Umben. [D] Löschen [LEERT.] Sort. [L] Sprache [?] Hilfe [Q] Ende",
        "tui_footer_commands": "[ENTER] Start [E] Edit [A] Neu [M] Ändern [Y] Klonen [D] Löschen [LEERT.] Sort. [L] Sprache",
        # TUI Status messages & dialogs
        "status_welcome": "ENTER drücken zum Ausführen eines Befehls. '?' für Hilfe.",
        "status_search_active": "Suchmodus aktiv. Tippen zum Filtern. [ESC] zum Beenden.",
        "status_search_done": "Suchfilter beendet.",
        "status_search_applied": "Filter angewendet: '{query}'",
        "status_executed": "Ausgeführt: {cmd}",
        "status_cmd_added": "Neuer Befehl erfolgreich hinzugefügt!",
        "status_cmd_updated": "Befehl erfolgreich aktualisiert!",
        "status_cmd_cloned": "'{title}' geklont! 'm' drücken zum Bearbeiten.",
        "status_clone_select_cmd_panel": "Zum Klonen ins Befehle-Feld wechseln (TAB).",
        "status_cmd_deleted": "Befehl gelöscht.",
        "status_config_reloaded": "Konfigurationsdatei neu geladen: {path}",
        "status_lang_changed": "Sprache eingestellt: Deutsch",
        "modal_fast_edit_title": "Schnellbearbeitung",
        "modal_fast_edit_prompt": "Befehl vor der Ausführung bearbeiten:",
        "modal_del_cmd_title": "Löschen bestätigen",
        "modal_del_cmd_prompt": "'{title}' löschen? 'ja' zum Bestätigen eingeben:",
        # Category CRUD dialogs & status
        "modal_add_cat_title": "Neue Kategorie",
        "modal_add_cat_prompt": "Name der neuen Kategorie (z.B. Docker, Backup):",
        "status_cat_invalid": "Ungültiger Kategoriename.",
        "status_cat_exists": "Eine Kategorie namens '{name}' existiert bereits.",
        "status_cat_created": "Kategorie '{name}' erfolgreich erstellt!",
        "status_cat_protected_rename": "Systemkategorie '{name}' kann nicht umbenannt werden.",
        "modal_rename_cat_title": "Kategorie umbenennen",
        "modal_rename_cat_prompt": "Neuer Name für '{name}':",
        "status_cat_rename_exists": "Umbenennen nicht möglich: '{name}' existiert bereits.",
        "status_cat_renamed": "Kategorie umbenannt in '{name}'.",
        "status_cat_protected_delete": "Systemkategorie '{name}' kann nicht gelöscht werden.",
        "modal_del_cat_title": "Kategorie löschen: {name}",
        "modal_del_cat_empty_prompt": "Leere Kategorie. 'ja' zum Bestätigen eingeben:",
        "modal_del_cat_nonempty_prompt": "{label_cmds}: 'verschieben' (Custom) oder 'loschen' (alles):",
        "count_one_cmd": "1 Befehl",
        "count_many_cmds": "{count} Befehle",
        "status_cat_del_cancelled": "Löschen der Kategorie abgebrochen.",
        "status_cat_deleted_empty": "Kategorie '{name}' gelöscht.",
        "status_cat_deleted_all": "Kategorie '{name}' und {label_cmds} gelöscht.",
        "status_cat_deleted_moved": "Kategorie '{name}' gelöscht ({label_cmds} nach Custom verschoben).",
        # Reorder status
        "status_reorder_need_2_cats": "Mindestens 2 Kategorien zum Sortieren erforderlich.",
        "status_reorder_cat_start": "Sortiere '{name}': HOCH/RUNTER schieben, LEERTASTE fixieren, ESC abbrechen.",
        "status_reorder_clear_search": "Suchfilter vor dem Sortieren leeren.",
        "status_reorder_need_2_cmds": "Mindestens 2 Befehle in der Gruppe zum Sortieren erforderlich.",
        "status_reorder_cmd_start": "Sortiere '{title}': HOCH/RUNTER schieben, LEERTASTE fixieren, ESC abbrechen.",
        "status_reorder_cat_saved": "Neue Kategoriereihenfolge gespeichert!",
        "status_reorder_cmd_saved": "Neue Befehlsreihenfolge gespeichert!",
        "status_reorder_unchanged": "Position bestätigt (keine Änderung).",
        "status_reorder_cat_cancelled": "Kategoriesortierung abgebrochen.",
        "status_reorder_cmd_cancelled": "Sortierung abgebrochen.",
    },
}


def t(key: str, /, **kwargs) -> str:
    """Translates key into the currently active language, formatting placeholders if provided."""
    return t_lang(get_language(), key, **kwargs)


def t_lang(lang: str, key: str, /, **kwargs) -> str:
    """Translates key into a specific language ('it', 'en', 'fr', 'es', 'pt', 'de')."""
    active = normalize_language(lang) or "en"
    table = TRANSLATIONS.get(active, TRANSLATIONS["en"])
    text = table.get(key)
    if text is None:
        text = TRANSLATIONS["en"].get(key, key)
    if kwargs:
        return text.format(**kwargs)
    return text


def localize_param_description(name: str, desc: Optional[str], lang: Optional[str] = None) -> str:
    """
    Returns desc verbatim if the user set a custom description.
    If desc is empty or matches the auto-generated default placeholder description
    in any supported language (e.g. 'Valore per <name>', 'Value for <name>', ...),
    returns the default description translated into the active (or requested) language.
    """
    target_lang = normalize_language(lang) or get_language()
    cleaned = (desc or "").strip()
    if not cleaned:
        return t_lang(target_lang, "param_default_desc", name=name)

    auto_defaults = {
        t_lang(code, "param_default_desc", name=name).lower()
        for code in SUPPORTED_LANGUAGES
    }
    if cleaned.lower() in auto_defaults:
        return t_lang(target_lang, "param_default_desc", name=name)
    return cleaned
