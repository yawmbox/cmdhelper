# Struttura Dati di CMDHELPER

## 1. Archiviazione e Percorso del File

CMDHELPER utilizza un file JSON locale (zero dipendenze esterne, gestito in `cmdhelper_app/db.py`) come database persistente dei comandi:

- **Percorso standard**: `~/.config/cmdhelper/commands.json`
- **Override XDG**: se la variabile d'ambiente `XDG_CONFIG_HOME` è impostata, viene usato `$XDG_CONFIG_HOME/cmdhelper/commands.json`.
- **Inizializzazione automatica**: se il file non esiste (o risulta corrotto/non valido), viene creato automaticamente con il set di comandi predefiniti `DEFAULT_COMMANDS` definiti in `cmdhelper_app/default_commands.py`.
- **Scrittura atomica**: `CommandDatabase.save()` scrive prima su `commands.tmp` (UTF-8, indentazione 2 spazi, `ensure_ascii=False`) e poi sostituisce il file target con `Path.replace()` per evitare corruzioni.

---

## 2. Schema del Documento JSON

### Oggetto radice

| Campo | Tipo | Obbligatorio | Descrizione |
| :--- | :--- | :---: | :--- |
| `version` | `integer` | Sì | Versione dello schema dati (attualmente `1`). |
| `commands` | `array<Command>` | Sì | Lista ordinata di oggetti comando. I nuovi comandi aggiunti dall'utente vengono inseriti in testa (`index 0`). |

> Nota di compatibilità: in lettura (`CommandDatabase.load()`), è supportato anche il formato legacy in cui la radice del JSON è direttamente una `list` di comandi.

---

### Oggetto `Command`

| Campo | Tipo | Default / Generazione | Descrizione |
| :--- | :--- | :--- | :--- |
| `id` | `string` | `custom_<8 hex uuid>` per nuovi comandi | Identificatore univoco del comando (es. `net_ping`, `custom_a1b2c3d4`). |
| `title` | `string` | `"Comando personalizzato"` se vuoto | Titolo breve mostrato nella lista comandi. |
| `category` | `string` | `"Custom"` se vuoto (`"Generale"` in fallback lettura) | Nome della categoria di appartenenza. |
| `command` | `string` | Obbligatorio | Template del comando shell; può contenere segnaposto nella forma `{nome_parametro}`. |
| `description` | `string` | `""` | Descrizione testuale del comando. |
| `tags` | `array<string>` | `[]` | Lista di parole chiave utilizzate nella ricerca full-text. |
| `params` | `array<Param>` | Estratto automaticamente da `command` | Metadati (valore di default e descrizione) dei segnaposto presenti in `command`. |

---

### Oggetto `Param` (elemento di `commands[].params`)

| Campo | Tipo | Default | Descrizione |
| :--- | :--- | :--- | :--- |
| `name` | `string` | Estratto da `{name}` | Nome esatto del segnaposto corrispondente alla regex `\{([a-zA-Z0-9_]+)\}`. |
| `default` | `string` | `""` | Valore di default precompilato nel modale di esecuzione e modificabile dalla TUI (`a`/`m`) o dal JSON. |
| `description` | `string` | `"Valore per <name>"` | Descrizione mostrata all'utente durante la compilazione dei parametri e nel pannello dettagli. |

---

## 3. Regole Applicative sui Dati

### Estrazione e sincronizzazione dei segnaposto
- La funzione `extract_placeholders(command_str)` (`cmdhelper_app/db.py`) estrae tutti i segnaposto tramite `re.findall(r"\{([a-zA-Z0-9_]+)\}", command_str)` deduplicandoli e mantenendo l'ordine di prima apparizione.
- In creazione (`add_command`) e modifica (`update_command`), l'array `params` viene sempre sincronizzato con i segnaposto effettivamente presenti in `command`, conservando `default` e `description` dei segnaposto già configurati.
- Nella TUI, `prompt_add_edit_command()` invoca `prompt_configure_params()` quando la sintassi contiene almeno un segnaposto, permettendo di impostare `default` e `description` prima del salvataggio.

### Ordinamento delle categorie (`CommandDatabase.get_categories()`)
Le categorie esposte dalla UI e dalla CLI seguono questo ordine fisso:
1. **`Custom`** (sempre presente in prima posizione e selezionata per default all'avvio della TUI, anche se vuota)
2. **`Tutti i comandi`** (categoria virtuale che disattiva il filtro per categoria)
3. Tutte le altre categorie distinte presenti nei comandi, ordinate alfabeticamente (con normalizzazione `.strip()`).

### Categorie predefinite in `DEFAULT_COMMANDS`
- `Dischi & Storage`
- `File & Archivi`
- `Git`
- `MX-Linux & Hardware`
- `Pacchetti APT`
- `Rete & SSH`
- `Sistema & Processi`
- `Utenti & Permessi`

---

## 4. Esempio di File `commands.json`

```json
{
  "version": 1,
  "commands": [
    {
      "id": "custom_9f8e7d6c",
      "title": "Connessione SSH server VPS",
      "category": "Custom",
      "command": "ssh -p {porta} {utente}@{host}",
      "description": "Accesso rapido SSH al server remoto",
      "tags": ["ssh", "vps", "remoto"],
      "params": [
        {
          "name": "porta",
          "default": "22",
          "description": "Porta SSH"
        },
        {
          "name": "utente",
          "default": "qsecofr",
          "description": "Nome utente SSH"
        },
        {
          "name": "host",
          "default": "vps641353",
          "description": "Indirizzo IP o hostname"
        }
      ]
    }
  ]
}
```

