"""
Default command set pre-populated for CMDHELPER.
Contains categorized useful Linux/MX-Linux commands with placeholders in Italian and English.
"""

import copy
from typing import Any, Dict, List, Optional
from .default_commands_extra import EXTRA_DEFAULT_COMMANDS
from .i18n import get_language, normalize_language

DEFAULT_COMMANDS_IT: List[Dict[str, Any]] = [
    # --- RETE & SSH ---
    {
        "id": "net_ports",
        "title": "Mostra porte di rete in ascolto",
        "category": "Rete & SSH",
        "command": "sudo ss -tulpn",
        "description": "Elenca tutti i socket/porte in ascolto TCP e UDP con relativi processi e PID.",
        "tags": ["netstat", "ss", "porte", "listening", "network", "rete"],
        "params": []
    },
    {
        "id": "net_ip_addr",
        "title": "Mostra indirizzi IP delle interfacce",
        "category": "Rete & SSH",
        "command": "ip -br a",
        "description": "Mostra gli indirizzi IP assegnati a ciascuna interfaccia di rete in formato sintetico.",
        "tags": ["ip", "ifconfig", "interfacce", "address", "network"],
        "params": []
    },
    {
        "id": "net_ping",
        "title": "Ping indirizzo IP o dominio",
        "category": "Rete & SSH",
        "command": "ping -c {conteggio} {host}",
        "description": "Verifica la connettività di rete inviando pacchetti ICMP.",
        "tags": ["ping", "icmp", "connettivita"],
        "params": [
            {"name": "conteggio", "default": "4", "description": "Numero di pacchetti da inviare"},
            {"name": "host", "default": "8.8.8.8", "description": "Indirizzo IP o nome di dominio"}
        ]
    },
    {
        "id": "net_scp",
        "title": "Copia file via SCP a un server remoto",
        "category": "Rete & SSH",
        "command": "scp -P {porta} {file_locale} {utente}@{host_remoto}:{percorso_remoto}",
        "description": "Trasferisce in modo sicuro un file da locale a un host SSH remoto.",
        "tags": ["scp", "ssh", "copia", "trasferimento", "remote"],
        "params": [
            {"name": "porta", "default": "22", "description": "Porta SSH del server remoto"},
            {"name": "file_locale", "default": "./documento.txt", "description": "File locale da inviare"},
            {"name": "utente", "default": "root", "description": "Nome utente remoto"},
            {"name": "host_remoto", "default": "192.168.1.100", "description": "IP o dominio del server remoto"},
            {"name": "percorso_remoto", "default": "~/destination/", "description": "Cartella di destinazione sul server remoto"}
        ]
    },
    {
        "id": "net_rsync",
        "title": "Sincronizza cartella via Rsync (con progresso)",
        "category": "Rete & SSH",
        "command": "rsync -avz --progress -e 'ssh -p {porta}' {sorgente} {utente}@{host_remoto}:{destinazione}",
        "description": "Sincronizza file e directory locali verso un server remoto mostrando la barra di avanzamento.",
        "tags": ["rsync", "sync", "backup", "ssh", "trasferimento"],
        "params": [
            {"name": "porta", "default": "22", "description": "Porta SSH"},
            {"name": "sorgente", "default": "./cartella/", "description": "Cartella locale da sincronizzare"},
            {"name": "utente", "default": "user", "description": "Nome utente remoto"},
            {"name": "host_remoto", "default": "192.168.1.50", "description": "IP del server remoto"},
            {"name": "destinazione", "default": "/backup/", "description": "Percorso remoto di destinazione"}
        ]
    },
    {
        "id": "net_ssh_copy_key",
        "title": "Copia chiave SSH per accesso senza password",
        "category": "Rete & SSH",
        "command": "ssh-copy-id -p {porta} {utente}@{host_remoto}",
        "description": "Installa la chiave pubblica SSH sul server remoto per abilitare il login autenticato senza password.",
        "tags": ["ssh", "key", "pubkey", "autenticazione", "ssh-copy-id"],
        "params": [
            {"name": "porta", "default": "22", "description": "Porta SSH"},
            {"name": "utente", "default": "user", "description": "Nome utente remoto"},
            {"name": "host_remoto", "default": "192.168.1.100", "description": "IP o nome host remoto"}
        ]
    },
    {
        "id": "net_curl_headers",
        "title": "Verifica gli header HTTP di un sito web",
        "category": "Rete & SSH",
        "command": "curl -I -L {url}",
        "description": "Mostra solo gli header HTTP di risposta (stato, server, cookie, redirect).",
        "tags": ["curl", "http", "headers", "web", "url"],
        "params": [
            {"name": "url", "default": "https://example.com", "description": "URL del sito da verificare"}
        ]
    },

    # --- FILE & ARCHIVI ---
    {
        "id": "archive_tar_gz_create",
        "title": "Crea archivio compresso .tar.gz",
        "category": "File & Archivi",
        "command": "tar -czvf {nome_archivio}.tar.gz {cartella_o_file}",
        "description": "Crea un file archivio compresso con gzip contenente la cartella o i file specificati.",
        "tags": ["tar", "gzip", "compress", "compressione", "archivio"],
        "params": [
            {"name": "nome_archivio", "default": "backup_files", "description": "Nome dell'archivio senza estensione"},
            {"name": "cartella_o_file", "default": "./documenti", "description": "Cartella o file da archiviare"}
        ]
    },
    {
        "id": "archive_tar_gz_extract",
        "title": "Estrai archivio .tar.gz",
        "category": "File & Archivi",
        "command": "tar -xzvf {file_archivio}.tar.gz -C {cartella_destinazione}",
        "description": "Estrae il contenuto di un archivio .tar.gz nella cartella specificata.",
        "tags": ["tar", "gzip", "extract", "estrazione", "decompressione"],
        "params": [
            {"name": "file_archivio", "default": "archivio", "description": "Nome del file archivio (senza .tar.gz)"},
            {"name": "cartella_destinazione", "default": ".", "description": "Cartella dove estrarre i file"}
        ]
    },
    {
        "id": "file_find_by_name",
        "title": "Cerca file per nome ricorsivamente",
        "category": "File & Archivi",
        "command": "find {percorso} -name \"{pattern}\" 2>/dev/null",
        "description": "Cerca ricorsivamente tutti i file la cui denominazione corrisponde al pattern inserito.",
        "tags": ["find", "cerca", "search", "file", "pattern"],
        "params": [
            {"name": "percorso", "default": ".", "description": "Directory da cui avviare la ricerca"},
            {"name": "pattern", "default": "*.log", "description": "Pattern di ricerca file (es. *.txt, *.log, *config*)"}
        ]
    },
    {
        "id": "file_find_large",
        "title": "Trova file più grandi di una certa dimensione",
        "category": "File & Archivi",
        "command": "find {percorso} -type f -size +{dimensione}M -exec ls -lh {} + 2>/dev/null",
        "description": "Elenca i file singoli che superano la dimensione in Megabyte indicata.",
        "tags": ["find", "large", "spazio", "dimensione", "file grandi"],
        "params": [
            {"name": "percorso", "default": "/", "description": "Percorso da scansionare"},
            {"name": "dimensione", "default": "100", "description": "Dimensione minima in Megabyte (MB)"}
        ]
    },
    {
        "id": "file_grep_text",
        "title": "Cerca testo all'interno di file ricorsivamente",
        "category": "File & Archivi",
        "command": "grep -rnw \"{testo_da_cercare}\" {directory}",
        "description": "Cerca la stringa di testo specificata all'interno di tutti i file presenti nella directory e sotto-directory.",
        "tags": ["grep", "testo", "ricerca", "search", "stringa"],
        "params": [
            {"name": "testo_da_cercare", "default": "ERROR", "description": "Parola o frase da cercare"},
            {"name": "directory", "default": "./", "description": "Directory in cui effettuare la ricerca"}
        ]
    },
    {
        "id": "file_symlink",
        "title": "Crea un collegamento simbolico (Symlink)",
        "category": "File & Archivi",
        "command": "ln -s {file_o_cartella_originale} {nome_symlink}",
        "description": "Crea un link simbolico verso un file o una directory esistente.",
        "tags": ["ln", "symlink", "link", "collegamento"],
        "params": [
            {"name": "file_o_cartella_originale", "default": "/var/log/syslog", "description": "Percorso del file o cartella sorgente reale"},
            {"name": "nome_symlink", "default": "./syslog_link", "description": "Nome del link da creare"}
        ]
    },

    # --- SISTEMA & PROCESSI ---
    {
        "id": "sys_top_procs",
        "title": "Mostra i primi processi per consumo CPU",
        "category": "Sistema & Processi",
        "command": "ps aux --sort=-%cpu | head -n {righe}",
        "description": "Elenca i processi in esecuzione ordinati per utilizzo percentuale di CPU.",
        "tags": ["ps", "cpu", "processi", "top", "risorse"],
        "params": [
            {"name": "righe", "default": "10", "description": "Numero di processi da mostrare"}
        ]
    },
    {
        "id": "sys_mem_procs",
        "title": "Mostra i primi processi per consumo RAM",
        "category": "Sistema & Processi",
        "command": "ps aux --sort=-%mem | head -n {righe}",
        "description": "Elenca i processi ordinati in base al consumo di memoria RAM.",
        "tags": ["ps", "ram", "memoria", "processi", "risorse"],
        "params": [
            {"name": "righe", "default": "10", "description": "Numero di processi da mostrare"}
        ]
    },
    {
        "id": "sys_systemctl_status",
        "title": "Verifica stato di un servizio Systemd",
        "category": "Sistema & Processi",
        "command": "systemctl status {servizio}",
        "description": "Mostra lo stato di esecuzione, i log recenti e l'abilitazione all'avvio di un servizio.",
        "tags": ["systemd", "systemctl", "servizio", "status", "daemon"],
        "params": [
            {"name": "servizio", "default": "ssh", "description": "Nome del servizio (es. ssh, nginx, apache2, docker)"}
        ]
    },
    {
        "id": "sys_systemctl_restart",
        "title": "Riavvia un servizio Systemd",
        "category": "Sistema & Processi",
        "command": "sudo systemctl restart {servizio}",
        "description": "Riavvia immediatamente il servizio specificato.",
        "tags": ["systemctl", "restart", "servizio", "riavvio"],
        "params": [
            {"name": "servizio", "default": "ssh", "description": "Nome del servizio da riavviare"}
        ]
    },
    {
        "id": "sys_journalctl_service",
        "title": "Mostra log di un servizio in tempo reale",
        "category": "Sistema & Processi",
        "command": "sudo journalctl -u {servizio} -f -n {righe}",
        "description": "Visualizza gli ultimi log di un servizio Systemd e rimane in ascolto per nuovi log.",
        "tags": ["journalctl", "log", "systemd", "follow", "servizio"],
        "params": [
            {"name": "servizio", "default": "ssh", "description": "Nome del servizio"},
            {"name": "righe", "default": "50", "description": "Numero di ultime righe da visualizzare"}
        ]
    },
    {
        "id": "sys_kill_process_name",
        "title": "Termina tutti i processi con un determinato nome",
        "category": "Sistema & Processi",
        "command": "sudo pkill -f {nome_processo}",
        "description": "Invia il segnale di terminazione a tutti i processi corrispondenti al nome inserito.",
        "tags": ["kill", "pkill", "processo", "termina", "arresta"],
        "params": [
            {"name": "nome_processo", "default": "firefox", "description": "Nome o pattern del processo da terminare"}
        ]
    },

    # --- DISCHI & STORAGE ---
    {
        "id": "disk_space_df",
        "title": "Mostra spazio libero sui dischi (df)",
        "category": "Dischi & Storage",
        "command": "df -h -T",
        "description": "Visualizza lo spazio totale, occupato e disponibile su tutti i filesystem montati.",
        "tags": ["df", "dischi", "spazio", "disk", "storage", "filesystem"],
        "params": []
    },
    {
        "id": "disk_partitions_lsblk",
        "title": "Elenca dischi e partizioni (lsblk)",
        "category": "Dischi & Storage",
        "command": "lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINT,LABEL",
        "description": "Mostra in struttura ad albero i dispositivi di memorizzazione, le partizioni e i punti di montaggio.",
        "tags": ["lsblk", "partizioni", "dischi", "block", "devices"],
        "params": []
    },
    {
        "id": "disk_folder_usage",
        "title": "Mostra la dimensione delle cartelle principali",
        "category": "Dischi & Storage",
        "command": "du -h --max-depth=1 {percorso} 2>/dev/null | sort -hr",
        "description": "Calcola la dimensione totale di ogni sottocartella all'interno della directory specificata.",
        "tags": ["du", "dimensione", "cartelle", "spazio", "folder"],
        "params": [
            {"name": "percorso", "default": ".", "description": "Cartella da analizzare"}
        ]
    },
    {
        "id": "disk_mount_device",
        "title": "Monta una partizione o dispositivo esterno",
        "category": "Dischi & Storage",
        "command": "sudo mount {dispositivo} {punto_montaggio}",
        "description": "Collega una partizione di un disco o chiavetta USB a una cartella del sistema.",
        "tags": ["mount", "montaggio", "disco", "usb", "drive"],
        "params": [
            {"name": "dispositivo", "default": "/dev/sdb1", "description": "Dispositivo da montare (es. /dev/sdb1)"},
            {"name": "punto_montaggio", "default": "/mnt/usb", "description": "Directory di destinazione per il montaggio"}
        ]
    },

    # --- UTENTI & PERMESSI ---
    {
        "id": "user_chmod_recursive",
        "title": "Cambia permessi a file e sottocartelle ricorsivamente",
        "category": "Utenti & Permessi",
        "command": "chmod -R {permessi} {percorso}",
        "description": "Modifica i permessi di lettura/scrittura/esecuzione su tutti i file e cartelle del percorso.",
        "tags": ["chmod", "permessi", "755", "644", "ricorsivo"],
        "params": [
            {"name": "permessi", "default": "755", "description": "Notazione ottale (es. 755, 644, 700)"},
            {"name": "percorso", "default": "./cartella", "description": "Percorso su cui applicare i permessi"}
        ]
    },
    {
        "id": "user_chown_recursive",
        "title": "Cambia proprietario e gruppo ricorsivamente",
        "category": "Utenti & Permessi",
        "command": "sudo chown -R {utente}:{gruppo} {percorso}",
        "description": "Assegna la proprietà di un file o di un'intera struttura di directory a un utente e gruppo specifici.",
        "tags": ["chown", "proprietario", "utente", "gruppo", "owner"],
        "params": [
            {"name": "utente", "default": "$USER", "description": "Nome dell'utente proprietario"},
            {"name": "gruppo", "default": "$USER", "description": "Nome del gruppo proprietario"},
            {"name": "percorso", "default": "./cartella", "description": "Directory su cui cambiare la proprietà"}
        ]
    },
    {
        "id": "user_add_sudo",
        "title": "Aggiungi utente esistente al gruppo Sudo/Admin",
        "category": "Utenti & Permessi",
        "command": "sudo usermod -aG sudo {nome_utente}",
        "description": "Abilita un utente all'esecuzione dei comandi privilegiati via sudo.",
        "tags": ["usermod", "sudo", "utenti", "admin", "privilegi"],
        "params": [
            {"name": "nome_utente", "default": "nuovoutente", "description": "Nome utente a cui assegnare i privilegi sudo"}
        ]
    },

    # --- PACCHETTI APT ---
    {
        "id": "apt_update_upgrade",
        "title": "Aggiorna lista pacchetti e sistema APT",
        "category": "Pacchetti APT",
        "command": "sudo apt update && sudo apt upgrade -y",
        "description": "Aggiorna il database dei repository Debian/MX-Linux ed esegue l'aggiornamento dei pacchetti installati.",
        "tags": ["apt", "update", "upgrade", "aggiornamento", "pacchetti"],
        "params": []
    },
    {
        "id": "apt_search_pkg",
        "title": "Cerca un pacchetto nel repository APT",
        "category": "Pacchetti APT",
        "command": "apt search {nome_pacchetto}",
        "description": "Cerca nei repository disponibili i pacchetti il cui nome o descrizione corrisponde al termine indicato.",
        "tags": ["apt", "search", "cerca", "pacchetto"],
        "params": [
            {"name": "nome_pacchetto", "default": "htop", "description": "Nome o parola chiave del pacchetto da cercare"}
        ]
    },
    {
        "id": "apt_install_pkg",
        "title": "Installa un nuovo pacchetto",
        "category": "Pacchetti APT",
        "command": "sudo apt install -y {nome_pacchetto}",
        "description": "Scarica ed installa il pacchetto specificato e le sue dipendenze.",
        "tags": ["apt", "install", "pacchetto", "installazione"],
        "params": [
            {"name": "nome_pacchetto", "default": "curl", "description": "Nome esatto del pacchetto da installare"}
        ]
    },
    {
        "id": "apt_autoremove",
        "title": "Rimuovi pacchetti inutilizzati e pulisci la cache",
        "category": "Pacchetti APT",
        "command": "sudo apt autoremove -y && sudo apt clean",
        "description": "Rimuove le dipendenze non più necessarie e cancella i file .deb scaricati in cache liberando spazio su disco.",
        "tags": ["apt", "autoremove", "clean", "pulizia", "cache"],
        "params": []
    },

    # --- GIT ---
    {
        "id": "git_status_short",
        "title": "Git status sintetico",
        "category": "Git",
        "command": "git status -sb",
        "description": "Mostra lo stato del repository Git in forma compatta con informazioni sul branch corrente.",
        "tags": ["git", "status", "branch", "vcs"],
        "params": []
    },
    {
        "id": "git_log_pretty",
        "title": "Git log grafico a una riga",
        "category": "Git",
        "command": "git log --oneline --graph --decorate -n {limite}",
        "description": "Visualizza la cronologia dei commit in un formato grafico sintetico ed elegante.",
        "tags": ["git", "log", "commit", "history", "graph"],
        "params": [
            {"name": "limite", "default": "15", "description": "Numero di commit recenti da visualizzare"}
        ]
    },
    {
        "id": "git_commit_all",
        "title": "Aggiungi modifiche ed esegui il Commit",
        "category": "Git",
        "command": "git add . && git commit -m \"{messaggio}\"",
        "description": "Aggiunge tutti i file modificati e crea un nuovo commit con il messaggio specificato.",
        "tags": ["git", "commit", "add", "salva"],
        "params": [
            {"name": "messaggio", "default": "Aggiornamento file di configurazione", "description": "Messaggio descrittivo del commit"}
        ]
    },
    {
        "id": "git_undo_last_commit",
        "title": "Annulla l'ultimo commit mantenendo le modifiche ai file",
        "category": "Git",
        "command": "git reset --soft HEAD~1",
        "description": "Ripristina lo stato prima dell'ultimo commit lasciando le modifiche nel workspace per essere modificate.",
        "tags": ["git", "reset", "undo", "commit", "soft"],
        "params": []
    },

    # --- MX-LINUX & HARDWARE ---
    {
        "id": "mx_hardware_info",
        "title": "Informazioni complete sull'hardware del sistema (inxi)",
        "category": "MX-Linux & Hardware",
        "command": "inxi -Fxz",
        "description": "Report dettagliato su CPU, GPU, Scheda Madre, RAM, Dischi, Rete e versione Kernel/OS MX Linux.",
        "tags": ["inxi", "hardware", "system", "mx-linux", "specs", "cpu", "gpu"],
        "params": []
    },
    {
        "id": "mx_pci_devices",
        "title": "Elenca periferiche PCI (lspci)",
        "category": "MX-Linux & Hardware",
        "command": "lspci -nnk | grep -iA3 {tipo}",
        "description": "Mostra i dispositivi bus PCI (scheda video, scheda di rete, Wi-Fi) ed i relativi driver in uso.",
        "tags": ["lspci", "pci", "driver", "vga", "network", "hardware"],
        "params": [
            {"name": "tipo", "default": "vga", "description": "Filtro (es. vga, network, audio, wireless)"}
        ]
    },
    {
        "id": "mx_kernel_version",
        "title": "Mostra versione del Kernel e architettura",
        "category": "MX-Linux & Hardware",
        "command": "uname -srm",
        "description": "Visualizza il nome del kernel, la versione corrente e l'architettura della CPU (x86_64).",
        "tags": ["uname", "kernel", "mx-linux", "architettura", "system"],
        "params": []
    }
]


DEFAULT_COMMANDS_EN: List[Dict[str, Any]] = [
    # --- NETWORK & SSH ---
    {
        "id": "net_ports",
        "title": "Show listening network ports",
        "category": "Network & SSH",
        "command": "sudo ss -tulpn",
        "description": "Lists all listening TCP and UDP sockets/ports with associated processes and PIDs.",
        "tags": ["netstat", "ss", "ports", "listening", "network"],
        "params": []
    },
    {
        "id": "net_ip_addr",
        "title": "Show network interface IP addresses",
        "category": "Network & SSH",
        "command": "ip -br a",
        "description": "Displays assigned IP addresses for each network interface in brief format.",
        "tags": ["ip", "ifconfig", "interfaces", "address", "network"],
        "params": []
    },
    {
        "id": "net_ping",
        "title": "Ping an IP address or domain",
        "category": "Network & SSH",
        "command": "ping -c {count} {host}",
        "description": "Tests network connectivity by sending ICMP echo requests.",
        "tags": ["ping", "icmp", "connectivity", "network"],
        "params": [
            {"name": "count", "default": "4", "description": "Number of packets to send"},
            {"name": "host", "default": "8.8.8.8", "description": "IP address or domain name"}
        ]
    },
    {
        "id": "net_scp",
        "title": "Copy a file via SCP to a remote server",
        "category": "Network & SSH",
        "command": "scp -P {port} {local_file} {user}@{remote_host}:{remote_path}",
        "description": "Securely transfers a local file to a remote SSH host.",
        "tags": ["scp", "ssh", "copy", "transfer", "remote"],
        "params": [
            {"name": "port", "default": "22", "description": "Remote server SSH port"},
            {"name": "local_file", "default": "./document.txt", "description": "Local file to upload"},
            {"name": "user", "default": "root", "description": "Remote username"},
            {"name": "remote_host", "default": "192.168.1.100", "description": "Remote server IP or domain"},
            {"name": "remote_path", "default": "~/destination/", "description": "Destination path on remote server"}
        ]
    },
    {
        "id": "net_rsync",
        "title": "Sync folder via Rsync (with progress)",
        "category": "Network & SSH",
        "command": "rsync -avz --progress -e 'ssh -p {port}' {source} {user}@{remote_host}:{destination}",
        "description": "Synchronizes local files and folders to a remote server displaying transfer progress.",
        "tags": ["rsync", "sync", "backup", "ssh", "transfer"],
        "params": [
            {"name": "port", "default": "22", "description": "SSH port"},
            {"name": "source", "default": "./folder/", "description": "Local folder to sync"},
            {"name": "user", "default": "user", "description": "Remote username"},
            {"name": "remote_host", "default": "192.168.1.50", "description": "Remote server IP"},
            {"name": "destination", "default": "/backup/", "description": "Remote destination path"}
        ]
    },
    {
        "id": "net_ssh_copy_key",
        "title": "Copy SSH key for passwordless login",
        "category": "Network & SSH",
        "command": "ssh-copy-id -p {port} {user}@{remote_host}",
        "description": "Installs your public SSH key on a remote server to enable key-based login.",
        "tags": ["ssh", "key", "pubkey", "auth", "ssh-copy-id"],
        "params": [
            {"name": "port", "default": "22", "description": "SSH port"},
            {"name": "user", "default": "user", "description": "Remote username"},
            {"name": "remote_host", "default": "192.168.1.100", "description": "Remote IP or hostname"}
        ]
    },
    {
        "id": "net_curl_headers",
        "title": "Inspect HTTP response headers of a URL",
        "category": "Network & SSH",
        "command": "curl -I -L {url}",
        "description": "Shows only HTTP response headers (status, server, cookies, redirects).",
        "tags": ["curl", "http", "headers", "web", "url"],
        "params": [
            {"name": "url", "default": "https://example.com", "description": "Website URL to check"}
        ]
    },

    # --- FILES & ARCHIVES ---
    {
        "id": "archive_tar_gz_create",
        "title": "Create a .tar.gz compressed archive",
        "category": "Files & Archives",
        "command": "tar -czvf {archive_name}.tar.gz {target_path}",
        "description": "Creates a gzip-compressed tar archive containing the specified folder or files.",
        "tags": ["tar", "gzip", "compress", "archive"],
        "params": [
            {"name": "archive_name", "default": "backup_files", "description": "Archive name without extension"},
            {"name": "target_path", "default": "./documents", "description": "Folder or file to archive"}
        ]
    },
    {
        "id": "archive_tar_gz_extract",
        "title": "Extract a .tar.gz archive",
        "category": "Files & Archives",
        "command": "tar -xzvf {archive_file}.tar.gz -C {dest_folder}",
        "description": "Extracts the contents of a .tar.gz archive into the specified directory.",
        "tags": ["tar", "gzip", "extract", "decompress", "archive"],
        "params": [
            {"name": "archive_file", "default": "archive", "description": "Archive filename (without .tar.gz)"},
            {"name": "dest_folder", "default": ".", "description": "Target folder for extraction"}
        ]
    },
    {
        "id": "file_find_by_name",
        "title": "Recursively find files by name",
        "category": "Files & Archives",
        "command": "find {path} -name \"{pattern}\" 2>/dev/null",
        "description": "Recursively searches for all files matching the given name pattern.",
        "tags": ["find", "search", "file", "pattern"],
        "params": [
            {"name": "path", "default": ".", "description": "Starting directory for the search"},
            {"name": "pattern", "default": "*.log", "description": "Filename pattern (e.g. *.txt, *.log, *config*)"}
        ]
    },
    {
        "id": "file_find_large",
        "title": "Find files larger than a given size",
        "category": "Files & Archives",
        "command": "find {path} -type f -size +{size_mb}M -exec ls -lh {} + 2>/dev/null",
        "description": "Lists individual files exceeding the specified size in Megabytes.",
        "tags": ["find", "large", "space", "size", "disk"],
        "params": [
            {"name": "path", "default": "/", "description": "Path to scan"},
            {"name": "size_mb", "default": "100", "description": "Minimum size in Megabytes (MB)"}
        ]
    },
    {
        "id": "file_grep_text",
        "title": "Recursively search text inside files",
        "category": "Files & Archives",
        "command": "grep -rnw \"{search_text}\" {directory}",
        "description": "Searches for the specified text string inside all files in a directory tree.",
        "tags": ["grep", "text", "search", "string", "files"],
        "params": [
            {"name": "search_text", "default": "ERROR", "description": "Word or phrase to search"},
            {"name": "directory", "default": "./", "description": "Directory to search in"}
        ]
    },
    {
        "id": "file_symlink",
        "title": "Create a symbolic link (Symlink)",
        "category": "Files & Archives",
        "command": "ln -s {original_path} {symlink_name}",
        "description": "Creates a symbolic link pointing to an existing file or directory.",
        "tags": ["ln", "symlink", "link"],
        "params": [
            {"name": "original_path", "default": "/var/log/syslog", "description": "Target file or directory path"},
            {"name": "symlink_name", "default": "./syslog_link", "description": "Name of the link to create"}
        ]
    },

    # --- SYSTEM & PROCESSES ---
    {
        "id": "sys_top_procs",
        "title": "Show top processes by CPU usage",
        "category": "System & Processes",
        "command": "ps aux --sort=-%cpu | head -n {lines}",
        "description": "Lists running processes sorted by percentage of CPU consumption.",
        "tags": ["ps", "cpu", "processes", "top", "resources"],
        "params": [
            {"name": "lines", "default": "10", "description": "Number of lines to show"}
        ]
    },
    {
        "id": "sys_mem_procs",
        "title": "Show top processes by RAM usage",
        "category": "System & Processes",
        "command": "ps aux --sort=-%mem | head -n {lines}",
        "description": "Lists running processes sorted by RAM memory consumption.",
        "tags": ["ps", "ram", "memory", "processes", "resources"],
        "params": [
            {"name": "lines", "default": "10", "description": "Number of lines to show"}
        ]
    },
    {
        "id": "sys_systemctl_status",
        "title": "Check Systemd service status",
        "category": "System & Processes",
        "command": "systemctl status {service}",
        "description": "Shows running state, recent logs, and boot status of a Systemd service.",
        "tags": ["systemd", "systemctl", "service", "status", "daemon"],
        "params": [
            {"name": "service", "default": "ssh", "description": "Service name (e.g. ssh, nginx, apache2, docker)"}
        ]
    },
    {
        "id": "sys_systemctl_restart",
        "title": "Restart a Systemd service",
        "category": "System & Processes",
        "command": "sudo systemctl restart {service}",
        "description": "Immediately restarts the specified Systemd service.",
        "tags": ["systemctl", "restart", "service"],
        "params": [
            {"name": "service", "default": "ssh", "description": "Service name to restart"}
        ]
    },
    {
        "id": "sys_journalctl_service",
        "title": "Follow service logs in real time",
        "category": "System & Processes",
        "command": "sudo journalctl -u {service} -f -n {lines}",
        "description": "Displays recent logs for a Systemd service and follows new entries live.",
        "tags": ["journalctl", "log", "systemd", "follow", "service"],
        "params": [
            {"name": "service", "default": "ssh", "description": "Service name"},
            {"name": "lines", "default": "50", "description": "Number of recent lines to show"}
        ]
    },
    {
        "id": "sys_kill_process_name",
        "title": "Terminate all processes matching a name",
        "category": "System & Processes",
        "command": "sudo pkill -f {process_name}",
        "description": "Sends a termination signal to all processes matching the given pattern.",
        "tags": ["kill", "pkill", "process", "stop", "terminate"],
        "params": [
            {"name": "process_name", "default": "firefox", "description": "Process name or pattern to terminate"}
        ]
    },

    # --- DISKS & STORAGE ---
    {
        "id": "disk_space_df",
        "title": "Show free disk space (df)",
        "category": "Disks & Storage",
        "command": "df -h -T",
        "description": "Displays total, used, and available space across all mounted filesystems.",
        "tags": ["df", "disks", "space", "disk", "storage", "filesystem"],
        "params": []
    },
    {
        "id": "disk_partitions_lsblk",
        "title": "List disks and partitions (lsblk)",
        "category": "Disks & Storage",
        "command": "lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINT,LABEL",
        "description": "Displays storage devices, partitions, and mount points in tree format.",
        "tags": ["lsblk", "partitions", "disks", "block", "devices"],
        "params": []
    },
    {
        "id": "disk_folder_usage",
        "title": "Show sizes of top-level subfolders",
        "category": "Disks & Storage",
        "command": "du -h --max-depth=1 {path} 2>/dev/null | sort -hr",
        "description": "Calculates total disk usage of each subfolder inside the specified path.",
        "tags": ["du", "size", "folders", "space", "disk"],
        "params": [
            {"name": "path", "default": ".", "description": "Folder to analyze"}
        ]
    },
    {
        "id": "disk_mount_device",
        "title": "Mount a partition or external device",
        "category": "Disks & Storage",
        "command": "sudo mount {device} {mount_point}",
        "description": "Mounts a disk partition or USB drive onto a target directory.",
        "tags": ["mount", "disk", "usb", "drive"],
        "params": [
            {"name": "device", "default": "/dev/sdb1", "description": "Device to mount (e.g. /dev/sdb1)"},
            {"name": "mount_point", "default": "/mnt/usb", "description": "Destination mount directory"}
        ]
    },

    # --- USERS & PERMISSIONS ---
    {
        "id": "user_chmod_recursive",
        "title": "Recursively change file and folder permissions",
        "category": "Users & Permissions",
        "command": "chmod -R {permissions} {path}",
        "description": "Updates read/write/execute permissions on all files and subfolders in a path.",
        "tags": ["chmod", "permissions", "755", "644", "recursive"],
        "params": [
            {"name": "permissions", "default": "755", "description": "Octal mode (e.g. 755, 644, 700)"},
            {"name": "path", "default": "./folder", "description": "Path to apply permissions to"}
        ]
    },
    {
        "id": "user_chown_recursive",
        "title": "Recursively change owner and group",
        "category": "Users & Permissions",
        "command": "sudo chown -R {user}:{group} {path}",
        "description": "Assigns ownership of a file or entire directory tree to a specific user and group.",
        "tags": ["chown", "owner", "user", "group"],
        "params": [
            {"name": "user", "default": "$USER", "description": "Owner username"},
            {"name": "group", "default": "$USER", "description": "Owner group name"},
            {"name": "path", "default": "./folder", "description": "Directory to update ownership on"}
        ]
    },
    {
        "id": "user_add_sudo",
        "title": "Add an existing user to the Sudo/Admin group",
        "category": "Users & Permissions",
        "command": "sudo usermod -aG sudo {username}",
        "description": "Grants an existing user sudo privileges for administrative commands.",
        "tags": ["usermod", "sudo", "users", "admin", "privileges"],
        "params": [
            {"name": "username", "default": "newuser", "description": "Username to grant sudo access"}
        ]
    },

    # --- APT PACKAGES ---
    {
        "id": "apt_update_upgrade",
        "title": "Update package list and upgrade APT system",
        "category": "APT Packages",
        "command": "sudo apt update && sudo apt upgrade -y",
        "description": "Refreshes Debian/MX-Linux package indexes and upgrades installed packages.",
        "tags": ["apt", "update", "upgrade", "packages"],
        "params": []
    },
    {
        "id": "apt_search_pkg",
        "title": "Search for a package in APT repositories",
        "category": "APT Packages",
        "command": "apt search {package_name}",
        "description": "Searches available repositories for packages matching the given name or keyword.",
        "tags": ["apt", "search", "package"],
        "params": [
            {"name": "package_name", "default": "htop", "description": "Package name or keyword to search"}
        ]
    },
    {
        "id": "apt_install_pkg",
        "title": "Install a new package via APT",
        "category": "APT Packages",
        "command": "sudo apt install -y {package_name}",
        "description": "Downloads and installs the specified package and its dependencies.",
        "tags": ["apt", "install", "package"],
        "params": [
            {"name": "package_name", "default": "curl", "description": "Exact package name to install"}
        ]
    },
    {
        "id": "apt_autoremove",
        "title": "Remove unused packages and clean APT cache",
        "category": "APT Packages",
        "command": "sudo apt autoremove -y && sudo apt clean",
        "description": "Removes orphaned dependencies and clears cached .deb files to free disk space.",
        "tags": ["apt", "autoremove", "clean", "cleanup", "cache"],
        "params": []
    },

    # --- GIT ---
    {
        "id": "git_status_short",
        "title": "Compact Git status",
        "category": "Git",
        "command": "git status -sb",
        "description": "Shows Git repository status in short format including the active branch.",
        "tags": ["git", "status", "branch", "vcs"],
        "params": []
    },
    {
        "id": "git_log_pretty",
        "title": "One-line graphical Git log",
        "category": "Git",
        "command": "git log --oneline --graph --decorate -n {limit}",
        "description": "Displays recent commit history in a clean compact graph layout.",
        "tags": ["git", "log", "commit", "history", "graph"],
        "params": [
            {"name": "limit", "default": "15", "description": "Number of recent commits to display"}
        ]
    },
    {
        "id": "git_commit_all",
        "title": "Stage all changes and commit",
        "category": "Git",
        "command": "git add . && git commit -m \"{message}\"",
        "description": "Stages all modified files and creates a new commit with the given message.",
        "tags": ["git", "commit", "add", "save"],
        "params": [
            {"name": "message", "default": "Update configuration files", "description": "Descriptive commit message"}
        ]
    },
    {
        "id": "git_undo_last_commit",
        "title": "Undo last commit keeping file changes",
        "category": "Git",
        "command": "git reset --soft HEAD~1",
        "description": "Resets HEAD to the previous commit while keeping your changes staged in the workspace.",
        "tags": ["git", "reset", "undo", "commit", "soft"],
        "params": []
    },

    # --- MX-LINUX & HARDWARE ---
    {
        "id": "mx_hardware_info",
        "title": "Full system hardware report (inxi)",
        "category": "MX-Linux & Hardware",
        "command": "inxi -Fxz",
        "description": "Detailed report of CPU, GPU, Motherboard, RAM, Disks, Network, and Kernel/OS info.",
        "tags": ["inxi", "hardware", "system", "mx-linux", "specs", "cpu", "gpu"],
        "params": []
    },
    {
        "id": "mx_pci_devices",
        "title": "List PCI devices and drivers (lspci)",
        "category": "MX-Linux & Hardware",
        "command": "lspci -nnk | grep -iA3 {type}",
        "description": "Shows PCI bus devices (GPU, network, Wi-Fi) and their active kernel drivers.",
        "tags": ["lspci", "pci", "driver", "vga", "network", "hardware"],
        "params": [
            {"name": "type", "default": "vga", "description": "Filter (e.g. vga, network, audio, wireless)"}
        ]
    },
    {
        "id": "mx_kernel_version",
        "title": "Show Kernel version and CPU architecture",
        "category": "MX-Linux & Hardware",
        "command": "uname -srm",
        "description": "Displays the kernel name, release version, and CPU architecture (x86_64).",
        "tags": ["uname", "kernel", "mx-linux", "architecture", "system"],
        "params": []
    }
]

# Backward-compatible alias
DEFAULT_COMMANDS = DEFAULT_COMMANDS_IT


def get_default_commands(lang: Optional[str] = None) -> List[Dict[str, Any]]:
    """Returns a fresh deep copy of default commands in the requested (or active) language."""
    active = normalize_language(lang) or get_language()
    if active == "it":
        source = DEFAULT_COMMANDS_IT
    elif active in EXTRA_DEFAULT_COMMANDS:
        source = EXTRA_DEFAULT_COMMANDS[active]
    else:
        source = DEFAULT_COMMANDS_EN
    return copy.deepcopy(source)
