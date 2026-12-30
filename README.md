# CMDHELPER - Command Helper per Console e SSH (MX-Linux / Debian)

🇮🇹 **Italiano** | [🇬🇧 English](README.en.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇵🇹 Português](README.pt.md) | [🇩🇪 Deutsch](README.de.md)

**CMDHELPER** è un'applicazione terminale TUI (Terminal User Interface) leggera ed estremamente veloce progettata per MX-Linux e qualsiasi sistema basato su Debian. È pensata per essere invocata da console locale o da una sessione **SSH**.

Consente di memorizzare, organizzare, scorrere, cercare, personalizzare ed eseguire rapidamente comandi shell senza dover ricordare a memoria la sintassi esatta o scorrere infinitamente lo storico dei comandi.

---

## 🌟 Caratteristiche Principali

- 🚀 **Zero dipendenze esterne**: Sviluppato in Python 3 puro (`curses`, `json`, `subprocess`). Funziona immediatamente su qualsiasi server SSH senza dover installare librerie terze o virtual environment.
- 🌍 **Multilingua (6 Lingue: IT, EN, FR, ES, PT, DE)**: Rileva automaticamente la lingua del sistema (`LANG` / `LC_ALL`), permette di scegliere la lingua nella TUI con **`l`** (tramite modale di selezione salvato in `commands.json`), oppure di forzarla da CLI con `--lang it|en|fr|es|pt|de`.
- 🔍 **Ricerca Istantanea**: Digita `/` o `s` per cercare qualsiasi comando per titolo, sintassi, descrizione, tag o categoria.
- 📋 **Compilazione Guidata Parametri e Valori di Default**: Riconosce i segnaposto `{parametro}`, permette di impostare valori di default e descrizioni opzionali direttamente dalla TUI (`a` / `m`) e mostra una finestra modale per compilarli o confermarli prima dell'esecuzione.
- ↕️ **Riordino Interattivo, Clonazione e Gestione Categorie**: Riordina le voci dentro ogni gruppo — e le categorie stesse — con **`SPAZIO`** + frecce su/giù. Clona rapidamente un comando con **`y`** per modificarlo subito con `m`. Crea, rinomina ed elimina categorie direttamente dal pannello Categorie.
- ✏️ **Modifica Rapida "on-the-fly"**: Premi `e` per modificare liberamente la riga di comando finale prima dell'invio alla shell.
- 📂 **Supporto `cd` Persistente**: Eseguire comandi `cd` dentro CMDHELPER aggiorna la directory corrente sia per i comandi successivi nella stessa sessione sia nella shell padre all'uscita (tramite le funzioni wrapper configurate da `install.sh`).
- 💾 **Database JSON Personalizzabile**: I dati sono salvati atomicamente in `~/.config/cmdhelper/commands.json`. Puoi aggiungere, modificare ed eliminare comandi sia dall'interfaccia TUI sia editando direttamente il file JSON.
- 🌐 **Pre-popolato con 37 comandi utili**:
  - **Custom** (visualizzato per default all'avvio, seguito subito da **Tutti i comandi**)
  - Rete & SSH (`ss`, `ip`, `scp`, `rsync`, `ping`, `ssh-copy-id`, `curl`)
  - File & Archivi (`tar.gz`, `find`, `grep`, `ln -s`)
  - Sistema & Processi (`ps`, `systemctl`, `journalctl`, `pkill`)
  - Dischi & Storage (`df`, `lsblk`, `du`, `mount`)
  - Utenti & Permessi (`chmod -R`, `chown -R`, `usermod`)
  - Pacchetti APT (`apt update/upgrade`, `apt search/install`, `autoremove`)
  - Git (`status`, `log --graph`, `commit`, `reset --soft`)
  - MX-Linux & Hardware (`inxi`, `lspci`, `uname`)

---

## 📦 Installazione Rapida

È sufficiente eseguire lo script di installazione incluso:

```bash
./install.sh
```

Lo script installerà `cmdhelper` in `~/.local/bin` (o `/usr/local/bin` se eseguito da `root`) e configurerà le funzioni wrapper `cmdhelper` e **`ch`** nel tuo file `~/.bashrc` e `~/.zshrc` (abilitando il cambio directory persistente con `cd`).

Per ricaricare la configurazione nella sessione corrente:
```bash
source ~/.bashrc
```

---

## ⌨️ Modalità di Utilizzo

### 1. Interfaccia Grafica da Terminale (TUI)

Per avviare l'interfaccia completa:
```bash
cmdhelper
# oppure con il comando breve
ch
# per forzare la lingua nella sessione corrente (it, en, fr, es, pt, de)
ch --lang it
ch --lang en
```

#### Tastiera e Scorciatoie nella TUI:

| Tasto | Azione |
| :--- | :--- |
| **`SU` / `GIÙ`** oppure **`k` / `j`** | Scorrere la lista comandi o le categorie |
| **`TAB`** / **`FRECCIA SINISTRA / DESTRA`** | Spostarsi tra il pannello Categorie e la Lista Comandi |
| **`/`** oppure **`s`** | Attiva la ricerca in tempo reale |
| **`INVIO` / `ENTER`** | Apri la compilazione dei parametri ed esegui il comando |
| **`e`** | Modifica rapida del testo del comando prima di eseguirlo |
| **`a`** | Aggiungi un nuovo comando (o crea una nuova categoria dal pannello Categorie) |
| **`m`** | Modifica il comando selezionato (o rinomina la categoria dal pannello Categorie) |
| **`y`** | Clona il comando selezionato subito sotto l'originale (mantenendo tag e default dei parametri, pronto da modificare con `m`) |
| **`d`** oppure **`CANC`** | Elimina il comando selezionato (o elimina la categoria dal pannello Categorie, scegliendo se spostare i comandi in `Custom` o cancellarli) |
| **`SPAZIO`** | Attiva/conferma il riordino della voce o della categoria selezionata (`SU`/`GIÙ` per spostare, `SPAZIO` per fissare, `ESC` per annullare) |
| **`l`** | Apre il modale di selezione lingua (`IT`, `EN`, `FR`, `ES`, `PT`, `DE`) |
| **`c`** | Apre l'editor nano sul file di configurazione dei comandi |
| **`?`** oppure **`h`** | Mostra la schermata di aiuto e scorciatoie |
| **`q`** oppure **`ESC`** | Esci dall'applicazione (o annulla ricerca/riordino/modale) |

---

### 2. Uso da Riga di Comando (CLI Direct)

È anche possibile interagire con CMDHELPER senza aprire l'interfaccia grafica:

- **Cerca un comando specifico:**
  ```bash
  ch search ping
  ```

- **Elenca tutti i comandi salvati:**
  ```bash
  ch list
  ```

- **Aggiungi un nuovo comando da riga di comando:**
  ```bash
  ch add -t "Crea archivio zip" -c "zip -r {archivio}.zip {cartella}" -cat "Archivi" -d "Comprime una cartella in formato zip"
  ```

- **Mostra la versione o forza la lingua su qualsiasi sottocomando CLI:**
  ```bash
  ch --version
  ch --lang en list
  ch --lang it search ping
  ```

---

## 💡 Creazione di Comandi Personalizzati con Segnaposto e Default

Quando aggiungi o modifichi un comando (dalla TUI premendo `a` o `m`, via `ch add`, o dal file `~/.config/cmdhelper/commands.json`), puoi utilizzare la sintassi `{nome_parametro}`.

Esempio di comando:
```bash
rsync -avz --progress -e 'ssh -p {porta}' {sorgente} {utente}@{host_remoto}:{destinazione}
```

- Durante il salvataggio in TUI (`a` / `m`), se il comando contiene segnaposto si apre automaticamente il modale **Parametri Segnaposto** dove puoi impostare valore di **default** (`INVIO`) e **descrizione** opzionale (`D`) per ciascun parametro con anteprima live prima di salvare (`S`).
- Quando esegui il comando (`INVIO`), CMDHELPER precompila automaticamente i valori di default inseriti.

---

## 🔧 File di Configurazione

Tutti i dati (comandi, valori di default, categorie personalizzate, ordine delle categorie e lingua preferita) sono salvati in formato JSON leggibile nell'Home dell'utente:
`~/.config/cmdhelper/commands.json`

Puoi fare un backup o condividere il tuo file `commands.json` tra diversi server Linux o sessioni SSH.
