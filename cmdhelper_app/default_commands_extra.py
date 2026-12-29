"""
Localized default command sets for French ('fr'), Spanish ('es'),
Portuguese ('pt'), and German ('de').
All 37 commands mirror the IDs and structure of DEFAULT_COMMANDS_IT / EN.
"""

from typing import Any, Dict, List

DEFAULT_COMMANDS_FR: List[Dict[str, Any]] = [
    # --- RÉSEAU & SSH ---
    {
        "id": "net_ports",
        "title": "Afficher les ports réseau en écoute",
        "category": "Réseau & SSH",
        "command": "sudo ss -tulpn",
        "description": "Liste tous les sockets/ports TCP et UDP en écoute avec les processus et PID associés.",
        "tags": ["netstat", "ss", "ports", "ecoute", "reseau", "network"],
        "params": []
    },
    {
        "id": "net_ip_addr",
        "title": "Afficher les adresses IP des interfaces",
        "category": "Réseau & SSH",
        "command": "ip -br a",
        "description": "Affiche de manière concise les adresses IP attribuées à chaque interface réseau.",
        "tags": ["ip", "ifconfig", "interfaces", "adresse", "reseau"],
        "params": []
    },
    {
        "id": "net_ping",
        "title": "Envoyer un Ping vers une IP ou un domaine",
        "category": "Réseau & SSH",
        "command": "ping -c {nombre} {hote}",
        "description": "Teste la connectivité réseau en envoyant des paquets ICMP.",
        "tags": ["ping", "icmp", "connectivite", "reseau"],
        "params": [
            {"name": "nombre", "default": "4", "description": "Nombre de paquets à envoyer"},
            {"name": "hote", "default": "8.8.8.8", "description": "Adresse IP ou nom de domaine"}
        ]
    },
    {
        "id": "net_scp",
        "title": "Copier un fichier via SCP vers un serveur distant",
        "category": "Réseau & SSH",
        "command": "scp -P {port} {fichier_local} {utilisateur}@{hote_distant}:{chemin_distant}",
        "description": "Transfère de façon sécurisée un fichier local vers un hôte SSH distant.",
        "tags": ["scp", "ssh", "copie", "transfert", "distant"],
        "params": [
            {"name": "port", "default": "22", "description": "Port SSH du serveur distant"},
            {"name": "fichier_local", "default": "./document.txt", "description": "Fichier local à envoyer"},
            {"name": "utilisateur", "default": "root", "description": "Nom d'utilisateur distant"},
            {"name": "hote_distant", "default": "192.168.1.100", "description": "IP ou domaine du serveur distant"},
            {"name": "chemin_distant", "default": "~/destination/", "description": "Chemin de destination distant"}
        ]
    },
    {
        "id": "net_rsync",
        "title": "Synchroniser un dossier via Rsync (avec progression)",
        "category": "Réseau & SSH",
        "command": "rsync -avz --progress -e 'ssh -p {port}' {source} {utilisateur}@{hote_distant}:{destination}",
        "description": "Synchronise des fichiers locaux vers un serveur distant avec barre de progression.",
        "tags": ["rsync", "sync", "sauvegarde", "backup", "ssh", "transfert"],
        "params": [
            {"name": "port", "default": "22", "description": "Port SSH"},
            {"name": "source", "default": "./dossier/", "description": "Dossier local à synchroniser"},
            {"name": "utilisateur", "default": "user", "description": "Nom d'utilisateur distant"},
            {"name": "hote_distant", "default": "192.168.1.50", "description": "IP du serveur distant"},
            {"name": "destination", "default": "/backup/", "description": "Chemin de destination distant"}
        ]
    },
    {
        "id": "net_ssh_copy_key",
        "title": "Copier la clé SSH pour connexion sans mot de passe",
        "category": "Réseau & SSH",
        "command": "ssh-copy-id -p {port} {utilisateur}@{hote_distant}",
        "description": "Installe votre clé publique SSH sur le serveur distant pour l'authentification par clé.",
        "tags": ["ssh", "cle", "key", "pubkey", "authentification", "ssh-copy-id"],
        "params": [
            {"name": "port", "default": "22", "description": "Port SSH"},
            {"name": "utilisateur", "default": "user", "description": "Nom d'utilisateur distant"},
            {"name": "hote_distant", "default": "192.168.1.100", "description": "IP ou nom d'hôte distant"}
        ]
    },
    {
        "id": "net_curl_headers",
        "title": "Inspecter les en-têtes HTTP d'un site web",
        "category": "Réseau & SSH",
        "command": "curl -I -L {url}",
        "description": "Affiche uniquement les en-têtes de réponse HTTP (statut, serveur, cookies, redirections).",
        "tags": ["curl", "http", "headers", "entetes", "web", "url"],
        "params": [
            {"name": "url", "default": "https://example.com", "description": "URL du site à vérifier"}
        ]
    },

    # --- FICHIERS & ARCHIVES ---
    {
        "id": "archive_tar_gz_create",
        "title": "Créer une archive compressée .tar.gz",
        "category": "Fichiers & Archives",
        "command": "tar -czvf {nom_archive}.tar.gz {cible}",
        "description": "Crée une archive tar compressée avec gzip contenant le dossier ou les fichiers indiqués.",
        "tags": ["tar", "gzip", "compresser", "archive"],
        "params": [
            {"name": "nom_archive", "default": "backup_files", "description": "Nom de l'archive sans extension"},
            {"name": "cible", "default": "./documents", "description": "Dossier ou fichier à archiver"}
        ]
    },
    {
        "id": "archive_tar_gz_extract",
        "title": "Extraire une archive .tar.gz",
        "category": "Fichiers & Archives",
        "command": "tar -xzvf {fichier_archive}.tar.gz -C {dossier_destination}",
        "description": "Extrait le contenu d'une archive .tar.gz dans le répertoire indiqué.",
        "tags": ["tar", "gzip", "extraire", "decompression", "archive"],
        "params": [
            {"name": "fichier_archive", "default": "archive", "description": "Nom du fichier archive (sans .tar.gz)"},
            {"name": "dossier_destination", "default": ".", "description": "Dossier de destination"}
        ]
    },
    {
        "id": "file_find_by_name",
        "title": "Rechercher des fichiers par nom récursivement",
        "category": "Fichiers & Archives",
        "command": "find {chemin} -name \"{motif}\" 2>/dev/null",
        "description": "Recherche récursivement tous les fichiers dont le nom correspond au motif saisi.",
        "tags": ["find", "rechercher", "fichier", "motif"],
        "params": [
            {"name": "chemin", "default": ".", "description": "Répertoire de départ"},
            {"name": "motif", "default": "*.log", "description": "Motif de nom (ex. *.txt, *.log, *config*)"}
        ]
    },
    {
        "id": "file_find_large",
        "title": "Trouver les fichiers dépassant une certaine taille",
        "category": "Fichiers & Archives",
        "command": "find {chemin} -type f -size +{taille_mo}M -exec ls -lh {} + 2>/dev/null",
        "description": "Liste les fichiers dépassant la taille minimale indiquée en mégaoctets (Mo).",
        "tags": ["find", "volumineux", "espace", "taille", "disque"],
        "params": [
            {"name": "chemin", "default": "/", "description": "Chemin à analyser"},
            {"name": "taille_mo", "default": "100", "description": "Taille minimale en mégaoctets (Mo)"}
        ]
    },
    {
        "id": "file_grep_text",
        "title": "Rechercher du texte dans des fichiers récursivement",
        "category": "Fichiers & Archives",
        "command": "grep -rnw \"{texte}\" {dossier}",
        "description": "Recherche la chaîne spécifiée dans tous les fichiers d'un répertoire et ses sous-dossiers.",
        "tags": ["grep", "texte", "recherche", "fichiers"],
        "params": [
            {"name": "texte", "default": "ERROR", "description": "Mot ou expression à rechercher"},
            {"name": "dossier", "default": "./", "description": "Dossier dans lequel chercher"}
        ]
    },
    {
        "id": "file_symlink",
        "title": "Créer un lien symbolique (Symlink)",
        "category": "Fichiers & Archives",
        "command": "ln -s {cible_originale} {nom_lien}",
        "description": "Crée un lien symbolique vers un fichier ou un répertoire existant.",
        "tags": ["ln", "symlink", "lien"],
        "params": [
            {"name": "cible_originale", "default": "/var/log/syslog", "description": "Chemin du fichier ou dossier source"},
            {"name": "nom_lien", "default": "./syslog_link", "description": "Nom du lien à créer"}
        ]
    },

    # --- SYSTÈME & PROCESSUS ---
    {
        "id": "sys_top_procs",
        "title": "Afficher les processus les plus gourmands en CPU",
        "category": "Système & Processus",
        "command": "ps aux --sort=-%cpu | head -n {lignes}",
        "description": "Liste les processus actifs triés par pourcentage d'utilisation CPU.",
        "tags": ["ps", "cpu", "processus", "top", "ressources"],
        "params": [
            {"name": "lignes", "default": "10", "description": "Nombre de lignes à afficher"}
        ]
    },
    {
        "id": "sys_mem_procs",
        "title": "Afficher les processus les plus gourmands en RAM",
        "category": "Système & Processus",
        "command": "ps aux --sort=-%mem | head -n {lignes}",
        "description": "Liste les processus triés par consommation de mémoire RAM.",
        "tags": ["ps", "ram", "memoire", "processus", "ressources"],
        "params": [
            {"name": "lignes", "default": "10", "description": "Nombre de lignes à afficher"}
        ]
    },
    {
        "id": "sys_systemctl_status",
        "title": "Vérifier l'état d'un service Systemd",
        "category": "Système & Processus",
        "command": "systemctl status {service}",
        "description": "Affiche l'état d'exécution, les logs récents et l'activation au démarrage d'un service.",
        "tags": ["systemd", "systemctl", "service", "statut", "daemon"],
        "params": [
            {"name": "service", "default": "ssh", "description": "Nom du service (ex. ssh, nginx, apache2, docker)"}
        ]
    },
    {
        "id": "sys_systemctl_restart",
        "title": "Redémarrer un service Systemd",
        "category": "Système & Processus",
        "command": "sudo systemctl restart {service}",
        "description": "Redémarre immédiatement le service Systemd spécifié.",
        "tags": ["systemctl", "restart", "service", "redemarrer"],
        "params": [
            {"name": "service", "default": "ssh", "description": "Nom du service à redémarrer"}
        ]
    },
    {
        "id": "sys_journalctl_service",
        "title": "Suivre les journaux d'un service en temps réel",
        "category": "Système & Processus",
        "command": "sudo journalctl -u {service} -f -n {lignes}",
        "description": "Affiche les derniers logs d'un service Systemd et suit les nouvelles entrées en direct.",
        "tags": ["journalctl", "log", "systemd", "follow", "service"],
        "params": [
            {"name": "service", "default": "ssh", "description": "Nom du service"},
            {"name": "lignes", "default": "50", "description": "Nombre de lignes récentes à afficher"}
        ]
    },
    {
        "id": "sys_kill_process_name",
        "title": "Arrêter tous les processus correspondant à un nom",
        "category": "Système & Processus",
        "command": "sudo pkill -f {nom_processus}",
        "description": "Envoie un signal d'arrêt à tous les processus correspondant au motif saisi.",
        "tags": ["kill", "pkill", "processus", "arreter"],
        "params": [
            {"name": "nom_processus", "default": "firefox", "description": "Nom ou motif du processus à arrêter"}
        ]
    },

    # --- DISQUES & STOCKAGE ---
    {
        "id": "disk_space_df",
        "title": "Afficher l'espace disque disponible (df)",
        "category": "Disques & Stockage",
        "command": "df -h -T",
        "description": "Affiche l'espace total, utilisé et libre sur tous les systèmes de fichiers montés.",
        "tags": ["df", "disques", "espace", "stockage", "filesystem"],
        "params": []
    },
    {
        "id": "disk_partitions_lsblk",
        "title": "Lister les disques et partitions (lsblk)",
        "category": "Disques & Stockage",
        "command": "lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINT,LABEL",
        "description": "Affiche en arborescence les périphériques de stockage, partitions et points de montage.",
        "tags": ["lsblk", "partitions", "disques", "block"],
        "params": []
    },
    {
        "id": "disk_folder_usage",
        "title": "Afficher la taille des sous-dossiers principaux",
        "category": "Disques & Stockage",
        "command": "du -h --max-depth=1 {chemin} 2>/dev/null | sort -hr",
        "description": "Calcule la taille totale de chaque sous-dossier dans le répertoire indiqué.",
        "tags": ["du", "taille", "dossiers", "espace"],
        "params": [
            {"name": "chemin", "default": ".", "description": "Dossier à analyser"}
        ]
    },
    {
        "id": "disk_mount_device",
        "title": "Monter une partition ou un périphérique externe",
        "category": "Disques & Stockage",
        "command": "sudo mount {peripherique} {point_montage}",
        "description": "Monte une partition de disque ou une clé USB sur un répertoire cible.",
        "tags": ["mount", "montage", "disque", "usb"],
        "params": [
            {"name": "peripherique", "default": "/dev/sdb1", "description": "Périphérique à monter (ex. /dev/sdb1)"},
            {"name": "point_montage", "default": "/mnt/usb", "description": "Répertoire de montage"}
        ]
    },

    # --- UTILISATEURS & PERMISSIONS ---
    {
        "id": "user_chmod_recursive",
        "title": "Modifier les permissions récursivement",
        "category": "Utilisateurs & Permissions",
        "command": "chmod -R {permissions} {chemin}",
        "description": "Modifie les droits lecture/écriture/exécution sur tous les fichiers et sous-dossiers.",
        "tags": ["chmod", "permissions", "droits", "755", "644"],
        "params": [
            {"name": "permissions", "default": "755", "description": "Notation octale (ex. 755, 644, 700)"},
            {"name": "chemin", "default": "./dossier", "description": "Chemin cible"}
        ]
    },
    {
        "id": "user_chown_recursive",
        "title": "Changer le propriétaire et le groupe récursivement",
        "category": "Utilisateurs & Permissions",
        "command": "sudo chown -R {utilisateur}:{groupe} {chemin}",
        "description": "Attribue la propriété d'un fichier ou d'une arborescence à un utilisateur et un groupe.",
        "tags": ["chown", "proprietaire", "utilisateur", "groupe"],
        "params": [
            {"name": "utilisateur", "default": "$USER", "description": "Nom du propriétaire"},
            {"name": "groupe", "default": "$USER", "description": "Nom du groupe"},
            {"name": "chemin", "default": "./dossier", "description": "Répertoire cible"}
        ]
    },
    {
        "id": "user_add_sudo",
        "title": "Ajouter un utilisateur au groupe Sudo/Admin",
        "category": "Utilisateurs & Permissions",
        "command": "sudo usermod -aG sudo {utilisateur}",
        "description": "Accorde les privilèges sudo à un compte utilisateur existant.",
        "tags": ["usermod", "sudo", "utilisateurs", "admin"],
        "params": [
            {"name": "utilisateur", "default": "nouvelutilisateur", "description": "Nom de l'utilisateur"}
        ]
    },

    # --- PAQUETS APT ---
    {
        "id": "apt_update_upgrade",
        "title": "Mettre à jour la liste des paquets et le système APT",
        "category": "Paquets APT",
        "command": "sudo apt update && sudo apt upgrade -y",
        "description": "Actualise les dépôts Debian/MX-Linux et met à niveau les paquets installés.",
        "tags": ["apt", "update", "upgrade", "miseajour", "paquets"],
        "params": []
    },
    {
        "id": "apt_search_pkg",
        "title": "Rechercher un paquet dans les dépôts APT",
        "category": "Paquets APT",
        "command": "apt search {paquet}",
        "description": "Recherche les paquets disponibles correspondant au nom ou mot-clé saisi.",
        "tags": ["apt", "search", "rechercher", "paquet"],
        "params": [
            {"name": "paquet", "default": "htop", "description": "Nom ou mot-clé du paquet"}
        ]
    },
    {
        "id": "apt_install_pkg",
        "title": "Installer un nouveau paquet via APT",
        "category": "Paquets APT",
        "command": "sudo apt install -y {paquet}",
        "description": "Télécharge et installe le paquet spécifié ainsi que ses dépendances.",
        "tags": ["apt", "install", "paquet", "installation"],
        "params": [
            {"name": "paquet", "default": "curl", "description": "Nom exact du paquet à installer"}
        ]
    },
    {
        "id": "apt_autoremove",
        "title": "Supprimer les paquets inutilisés et vider le cache APT",
        "category": "Paquets APT",
        "command": "sudo apt autoremove -y && sudo apt clean",
        "description": "Supprime les dépendances orphelines et nettoie le cache des fichiers .deb.",
        "tags": ["apt", "autoremove", "clean", "nettoyage", "cache"],
        "params": []
    },

    # --- GIT ---
    {
        "id": "git_status_short",
        "title": "Statut Git synthétique",
        "category": "Git",
        "command": "git status -sb",
        "description": "Affiche l'état du dépôt Git au format court avec la branche courante.",
        "tags": ["git", "status", "branche", "vcs"],
        "params": []
    },
    {
        "id": "git_log_pretty",
        "title": "Historique Git graphique sur une ligne",
        "category": "Git",
        "command": "git log --oneline --graph --decorate -n {limite}",
        "description": "Affiche les derniers commits dans un format graphique compact.",
        "tags": ["git", "log", "commit", "historique", "graph"],
        "params": [
            {"name": "limite", "default": "15", "description": "Nombre de commits récents à afficher"}
        ]
    },
    {
        "id": "git_commit_all",
        "title": "Ajouter toutes les modifications et valider (Commit)",
        "category": "Git",
        "command": "git add . && git commit -m \"{message}\"",
        "description": "Indexe tous les fichiers modifiés et crée un nouveau commit avec le message fourni.",
        "tags": ["git", "commit", "add", "sauvegarder"],
        "params": [
            {"name": "message", "default": "Mise à jour des fichiers de configuration", "description": "Message descriptif du commit"}
        ]
    },
    {
        "id": "git_undo_last_commit",
        "title": "Annuler le dernier commit en gardant les modifications",
        "category": "Git",
        "command": "git reset --soft HEAD~1",
        "description": "Revient avant le dernier commit tout en conservant les changements dans l'espace de travail.",
        "tags": ["git", "reset", "annuler", "commit", "soft"],
        "params": []
    },

    # --- MX-LINUX & MATÉRIEL ---
    {
        "id": "mx_hardware_info",
        "title": "Rapport matériel complet du système (inxi)",
        "category": "MX-Linux & Matériel",
        "command": "inxi -Fxz",
        "description": "Rapport détaillé sur CPU, GPU, carte mère, RAM, disques, réseau et noyau/OS.",
        "tags": ["inxi", "materiel", "hardware", "mx-linux", "cpu", "gpu"],
        "params": []
    },
    {
        "id": "mx_pci_devices",
        "title": "Lister les périphériques PCI et pilotes (lspci)",
        "category": "MX-Linux & Matériel",
        "command": "lspci -nnk | grep -iA3 {type}",
        "description": "Affiche les périphériques PCI (carte graphique, réseau, Wi-Fi) et leurs pilotes actifs.",
        "tags": ["lspci", "pci", "pilote", "driver", "vga", "network"],
        "params": [
            {"name": "type", "default": "vga", "description": "Filtre (ex. vga, network, audio, wireless)"}
        ]
    },
    {
        "id": "mx_kernel_version",
        "title": "Afficher la version du noyau et l'architecture",
        "category": "MX-Linux & Matériel",
        "command": "uname -srm",
        "description": "Affiche le nom du noyau, sa version courante et l'architecture CPU (x86_64).",
        "tags": ["uname", "kernel", "noyau", "mx-linux", "architecture"],
        "params": []
    }
]


DEFAULT_COMMANDS_ES: List[Dict[str, Any]] = [
    # --- RED & SSH ---
    {
        "id": "net_ports",
        "title": "Mostrar puertos de red en escucha",
        "category": "Red & SSH",
        "command": "sudo ss -tulpn",
        "description": "Lista todos los sockets/puertos TCP y UDP en escucha con sus procesos y PID.",
        "tags": ["netstat", "ss", "puertos", "listening", "red", "network"],
        "params": []
    },
    {
        "id": "net_ip_addr",
        "title": "Mostrar direcciones IP de las interfaces",
        "category": "Red & SSH",
        "command": "ip -br a",
        "description": "Muestra de forma resumida las direcciones IP asignadas a cada interfaz de red.",
        "tags": ["ip", "ifconfig", "interfaces", "direccion", "red"],
        "params": []
    },
    {
        "id": "net_ping",
        "title": "Hacer ping a una dirección IP o dominio",
        "category": "Red & SSH",
        "command": "ping -c {cantidad} {host}",
        "description": "Comprueba la conectividad de red enviando paquetes ICMP.",
        "tags": ["ping", "icmp", "conectividad", "red"],
        "params": [
            {"name": "cantidad", "default": "4", "description": "Número de paquetes a enviar"},
            {"name": "host", "default": "8.8.8.8", "description": "Dirección IP o nombre de dominio"}
        ]
    },
    {
        "id": "net_scp",
        "title": "Copiar archivo vía SCP a un servidor remoto",
        "category": "Red & SSH",
        "command": "scp -P {puerto} {archivo_local} {usuario}@{host_remoto}:{ruta_remota}",
        "description": "Transfiere de forma segura un archivo local a un servidor SSH remoto.",
        "tags": ["scp", "ssh", "copiar", "transferencia", "remoto"],
        "params": [
            {"name": "puerto", "default": "22", "description": "Puerto SSH del servidor remoto"},
            {"name": "archivo_local", "default": "./documento.txt", "description": "Archivo local a enviar"},
            {"name": "usuario", "default": "root", "description": "Nombre de usuario remoto"},
            {"name": "host_remoto", "default": "192.168.1.100", "description": "IP o dominio del servidor remoto"},
            {"name": "ruta_remota", "default": "~/destination/", "description": "Carpeta de destino en el servidor"}
        ]
    },
    {
        "id": "net_rsync",
        "title": "Sincronizar carpeta vía Rsync (con progreso)",
        "category": "Red & SSH",
        "command": "rsync -avz --progress -e 'ssh -p {puerto}' {origen} {usuario}@{host_remoto}:{destino}",
        "description": "Sincroniza archivos y carpetas locales hacia un servidor remoto mostrando el progreso.",
        "tags": ["rsync", "sync", "backup", "ssh", "transferencia"],
        "params": [
            {"name": "puerto", "default": "22", "description": "Puerto SSH"},
            {"name": "origen", "default": "./carpeta/", "description": "Carpeta local a sincronizar"},
            {"name": "usuario", "default": "user", "description": "Usuario remoto"},
            {"name": "host_remoto", "default": "192.168.1.50", "description": "IP del servidor remoto"},
            {"name": "destino", "default": "/backup/", "description": "Ruta remota de destino"}
        ]
    },
    {
        "id": "net_ssh_copy_key",
        "title": "Copiar clave SSH para acceso sin contraseña",
        "category": "Red & SSH",
        "command": "ssh-copy-id -p {puerto} {usuario}@{host_remoto}",
        "description": "Instala tu clave pública SSH en el servidor remoto para iniciar sesión con clave.",
        "tags": ["ssh", "clave", "key", "pubkey", "ssh-copy-id"],
        "params": [
            {"name": "puerto", "default": "22", "description": "Puerto SSH"},
            {"name": "usuario", "default": "user", "description": "Usuario remoto"},
            {"name": "host_remoto", "default": "192.168.1.100", "description": "IP o nombre de host remoto"}
        ]
    },
    {
        "id": "net_curl_headers",
        "title": "Inspeccionar encabezados HTTP de un sitio web",
        "category": "Red & SSH",
        "command": "curl -I -L {url}",
        "description": "Muestra únicamente los encabezados HTTP de respuesta (estado, servidor, cookies, redirecciones).",
        "tags": ["curl", "http", "headers", "web", "url"],
        "params": [
            {"name": "url", "default": "https://example.com", "description": "URL del sitio a comprobar"}
        ]
    },

    # --- ARCHIVOS & COMPRESIÓN ---
    {
        "id": "archive_tar_gz_create",
        "title": "Crear archivo comprimido .tar.gz",
        "category": "Archivos & Compresión",
        "command": "tar -czvf {nombre_archivo}.tar.gz {ruta_objetivo}",
        "description": "Crea un archivo tar comprimido con gzip con la carpeta o archivos especificados.",
        "tags": ["tar", "gzip", "comprimir", "archivo"],
        "params": [
            {"name": "nombre_archivo", "default": "backup_files", "description": "Nombre del archivo sin extensión"},
            {"name": "ruta_objetivo", "default": "./documentos", "description": "Carpeta o archivo a archivar"}
        ]
    },
    {
        "id": "archive_tar_gz_extract",
        "title": "Extraer archivo .tar.gz",
        "category": "Archivos & Compresión",
        "command": "tar -xzvf {archivo}.tar.gz -C {carpeta_destino}",
        "description": "Extrae el contenido de un archivo .tar.gz en la carpeta indicada.",
        "tags": ["tar", "gzip", "extraer", "descomprimir"],
        "params": [
            {"name": "archivo", "default": "archivo", "description": "Nombre del archivo (sin .tar.gz)"},
            {"name": "carpeta_destino", "default": ".", "description": "Carpeta donde extraer los archivos"}
        ]
    },
    {
        "id": "file_find_by_name",
        "title": "Buscar archivos por nombre recursivamente",
        "category": "Archivos & Compresión",
        "command": "find {ruta} -name \"{patron}\" 2>/dev/null",
        "description": "Busca recursivamente todos los archivos cuyo nombre coincida con el patrón indicado.",
        "tags": ["find", "buscar", "archivo", "patron"],
        "params": [
            {"name": "ruta", "default": ".", "description": "Directorio inicial de búsqueda"},
            {"name": "patron", "default": "*.log", "description": "Patrón de nombre (ej. *.txt, *.log, *config*)"}
        ]
    },
    {
        "id": "file_find_large",
        "title": "Encontrar archivos más grandes que un tamaño dado",
        "category": "Archivos & Compresión",
        "command": "find {ruta} -type f -size +{tamano_mb}M -exec ls -lh {} + 2>/dev/null",
        "description": "Lista los archivos individuales que superan el tamaño especificado en megabytes.",
        "tags": ["find", "grandes", "espacio", "tamano"],
        "params": [
            {"name": "ruta", "default": "/", "description": "Ruta a escanear"},
            {"name": "tamano_mb", "default": "100", "description": "Tamaño mínimo en megabytes (MB)"}
        ]
    },
    {
        "id": "file_grep_text",
        "title": "Buscar texto dentro de archivos recursivamente",
        "category": "Archivos & Compresión",
        "command": "grep -rnw \"{texto}\" {directorio}",
        "description": "Busca la cadena de texto indicada dentro de todos los archivos del directorio.",
        "tags": ["grep", "texto", "buscar", "archivos"],
        "params": [
            {"name": "texto", "default": "ERROR", "description": "Palabra o frase a buscar"},
            {"name": "directorio", "default": "./", "description": "Directorio donde buscar"}
        ]
    },
    {
        "id": "file_symlink",
        "title": "Crear un enlace simbólico (Symlink)",
        "category": "Archivos & Compresión",
        "command": "ln -s {ruta_original} {nombre_enlace}",
        "description": "Crea un enlace simbólico apuntando a un archivo o carpeta existente.",
        "tags": ["ln", "symlink", "enlace"],
        "params": [
            {"name": "ruta_original", "default": "/var/log/syslog", "description": "Ruta del archivo o carpeta origen"},
            {"name": "nombre_enlace", "default": "./syslog_link", "description": "Nombre del enlace a crear"}
        ]
    },

    # --- SISTEMA & PROCESOS ---
    {
        "id": "sys_top_procs",
        "title": "Mostrar los procesos con mayor uso de CPU",
        "category": "Sistema & Procesos",
        "command": "ps aux --sort=-%cpu | head -n {lineas}",
        "description": "Lista los procesos en ejecución ordenados por porcentaje de uso de CPU.",
        "tags": ["ps", "cpu", "procesos", "top", "recursos"],
        "params": [
            {"name": "lineas", "default": "10", "description": "Número de líneas a mostrar"}
        ]
    },
    {
        "id": "sys_mem_procs",
        "title": "Mostrar los procesos con mayor uso de RAM",
        "category": "Sistema & Procesos",
        "command": "ps aux --sort=-%mem | head -n {lineas}",
        "description": "Lista los procesos ordenados por consumo de memoria RAM.",
        "tags": ["ps", "ram", "memoria", "procesos", "recursos"],
        "params": [
            {"name": "lineas", "default": "10", "description": "Número de líneas a mostrar"}
        ]
    },
    {
        "id": "sys_systemctl_status",
        "title": "Comprobar estado de un servicio Systemd",
        "category": "Sistema & Procesos",
        "command": "systemctl status {servicio}",
        "description": "Muestra el estado actual, registros recientes e inicio automático de un servicio.",
        "tags": ["systemd", "systemctl", "servicio", "estado", "daemon"],
        "params": [
            {"name": "servicio", "default": "ssh", "description": "Nombre del servicio (ej. ssh, nginx, apache2, docker)"}
        ]
    },
    {
        "id": "sys_systemctl_restart",
        "title": "Reiniciar un servicio Systemd",
        "category": "Sistema & Procesos",
        "command": "sudo systemctl restart {servicio}",
        "description": "Reinicia inmediatamente el servicio Systemd indicado.",
        "tags": ["systemctl", "restart", "servicio", "reiniciar"],
        "params": [
            {"name": "servicio", "default": "ssh", "description": "Nombre del servicio a reiniciar"}
        ]
    },
    {
        "id": "sys_journalctl_service",
        "title": "Ver logs de un servicio en tiempo real",
        "category": "Sistema & Procesos",
        "command": "sudo journalctl -u {servicio} -f -n {lineas}",
        "description": "Muestra los últimos registros de un servicio Systemd y sigue los nuevos en vivo.",
        "tags": ["journalctl", "log", "systemd", "follow", "servicio"],
        "params": [
            {"name": "servicio", "default": "ssh", "description": "Nombre del servicio"},
            {"name": "lineas", "default": "50", "description": "Número de líneas recientes a mostrar"}
        ]
    },
    {
        "id": "sys_kill_process_name",
        "title": "Finalizar todos los procesos con un nombre dado",
        "category": "Sistema & Procesos",
        "command": "sudo pkill -f {nombre_proceso}",
        "description": "Envía señal de terminación a todos los procesos que coincidan con el patrón.",
        "tags": ["kill", "pkill", "proceso", "detener"],
        "params": [
            {"name": "nombre_proceso", "default": "firefox", "description": "Nombre o patrón del proceso"}
        ]
    },

    # --- DISCOS & ALMACENAMIENTO ---
    {
        "id": "disk_space_df",
        "title": "Mostrar espacio libre en discos (df)",
        "category": "Discos & Almacenamiento",
        "command": "df -h -T",
        "description": "Muestra el espacio total, usado y disponible en todos los sistemas de archivos montados.",
        "tags": ["df", "discos", "espacio", "almacenamiento"],
        "params": []
    },
    {
        "id": "disk_partitions_lsblk",
        "title": "Listar discos y particiones (lsblk)",
        "category": "Discos & Almacenamiento",
        "command": "lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINT,LABEL",
        "description": "Muestra en árbol los dispositivos de almacenamiento, particiones y puntos de montaje.",
        "tags": ["lsblk", "particiones", "discos", "block"],
        "params": []
    },
    {
        "id": "disk_folder_usage",
        "title": "Mostrar tamaño de las subcarpetas principales",
        "category": "Discos & Almacenamiento",
        "command": "du -h --max-depth=1 {ruta} 2>/dev/null | sort -hr",
        "description": "Calcula el uso total de disco de cada subcarpeta dentro de la ruta indicada.",
        "tags": ["du", "tamano", "carpetas", "espacio"],
        "params": [
            {"name": "ruta", "default": ".", "description": "Carpeta a analizar"}
        ]
    },
    {
        "id": "disk_mount_device",
        "title": "Montar una partición o dispositivo externo",
        "category": "Discos & Almacenamiento",
        "command": "sudo mount {dispositivo} {punto_montaje}",
        "description": "Monta una partición de disco o memoria USB en una carpeta del sistema.",
        "tags": ["mount", "montar", "disco", "usb"],
        "params": [
            {"name": "dispositivo", "default": "/dev/sdb1", "description": "Dispositivo a montar (ej. /dev/sdb1)"},
            {"name": "punto_montaje", "default": "/mnt/usb", "description": "Directorio de destino"}
        ]
    },

    # --- USUARIOS & PERMISOS ---
    {
        "id": "user_chmod_recursive",
        "title": "Cambiar permisos de archivos y carpetas recursivamente",
        "category": "Usuarios & Permisos",
        "command": "chmod -R {permisos} {ruta}",
        "description": "Modifica permisos de lectura/escritura/ejecución en todos los archivos y subcarpetas.",
        "tags": ["chmod", "permisos", "755", "644"],
        "params": [
            {"name": "permisos", "default": "755", "description": "Notación octal (ej. 755, 644, 700)"},
            {"name": "ruta", "default": "./carpeta", "description": "Ruta objetivo"}
        ]
    },
    {
        "id": "user_chown_recursive",
        "title": "Cambiar propietario y grupo recursivamente",
        "category": "Usuarios & Permisos",
        "command": "sudo chown -R {usuario}:{grupo} {ruta}",
        "description": "Asigna la propiedad de un archivo o directorio completo a un usuario y grupo.",
        "tags": ["chown", "propietario", "usuario", "grupo"],
        "params": [
            {"name": "usuario", "default": "$USER", "description": "Usuario propietario"},
            {"name": "grupo", "default": "$USER", "description": "Grupo propietario"},
            {"name": "ruta", "default": "./carpeta", "description": "Directorio objetivo"}
        ]
    },
    {
        "id": "user_add_sudo",
        "title": "Añadir usuario existente al grupo Sudo/Admin",
        "category": "Usuarios & Permisos",
        "command": "sudo usermod -aG sudo {usuario}",
        "description": "Concede privilegios sudo a un usuario existente del sistema.",
        "tags": ["usermod", "sudo", "usuarios", "admin"],
        "params": [
            {"name": "usuario", "default": "nuevousuario", "description": "Nombre del usuario"}
        ]
    },

    # --- PAQUETES APT ---
    {
        "id": "apt_update_upgrade",
        "title": "Actualizar lista de paquetes y sistema APT",
        "category": "Paquetes APT",
        "command": "sudo apt update && sudo apt upgrade -y",
        "description": "Actualiza índices de repositorios Debian/MX-Linux y actualiza los paquetes instalados.",
        "tags": ["apt", "update", "upgrade", "actualizar", "paquetes"],
        "params": []
    },
    {
        "id": "apt_search_pkg",
        "title": "Buscar un paquete en los repositorios APT",
        "category": "Paquetes APT",
        "command": "apt search {paquete}",
        "description": "Busca paquetes disponibles cuyo nombre o descripción coincida con el término indicado.",
        "tags": ["apt", "search", "buscar", "paquete"],
        "params": [
            {"name": "paquete", "default": "htop", "description": "Nombre o palabra clave del paquete"}
        ]
    },
    {
        "id": "apt_install_pkg",
        "title": "Instalar un nuevo paquete con APT",
        "category": "Paquetes APT",
        "command": "sudo apt install -y {paquete}",
        "description": "Descarga e instala el paquete especificado junto con sus dependencias.",
        "tags": ["apt", "install", "paquete", "instalar"],
        "params": [
            {"name": "paquete", "default": "curl", "description": "Nombre exacto del paquete a instalar"}
        ]
    },
    {
        "id": "apt_autoremove",
        "title": "Eliminar paquetes no usados y limpiar caché APT",
        "category": "Paquetes APT",
        "command": "sudo apt autoremove -y && sudo apt clean",
        "description": "Elimina dependencias huérfanas y borra los archivos .deb en caché.",
        "tags": ["apt", "autoremove", "clean", "limpiar", "cache"],
        "params": []
    },

    # --- GIT ---
    {
        "id": "git_status_short",
        "title": "Estado de Git compacto",
        "category": "Git",
        "command": "git status -sb",
        "description": "Muestra el estado del repositorio Git en formato corto incluyendo la rama activa.",
        "tags": ["git", "status", "rama", "vcs"],
        "params": []
    },
    {
        "id": "git_log_pretty",
        "title": "Historial gráfico de Git en una línea",
        "category": "Git",
        "command": "git log --oneline --graph --decorate -n {limite}",
        "description": "Muestra el historial de commits recientes en un formato gráfico compacto.",
        "tags": ["git", "log", "commit", "historial", "graph"],
        "params": [
            {"name": "limite", "default": "15", "description": "Número de commits recientes a mostrar"}
        ]
    },
    {
        "id": "git_commit_all",
        "title": "Añadir todos los cambios y hacer Commit",
        "category": "Git",
        "command": "git add . && git commit -m \"{mensaje}\"",
        "description": "Prepara todos los archivos modificados y crea un commit con el mensaje indicado.",
        "tags": ["git", "commit", "add", "guardar"],
        "params": [
            {"name": "mensaje", "default": "Actualización de archivos de configuración", "description": "Mensaje descriptivo del commit"}
        ]
    },
    {
        "id": "git_undo_last_commit",
        "title": "Deshacer el último commit manteniendo los cambios",
        "category": "Git",
        "command": "git reset --soft HEAD~1",
        "description": "Revierte el último commit dejando los archivos modificados en el área de trabajo.",
        "tags": ["git", "reset", "deshacer", "commit", "soft"],
        "params": []
    },

    # --- MX-LINUX & HARDWARE ---
    {
        "id": "mx_hardware_info",
        "title": "Informe completo del hardware del sistema (inxi)",
        "category": "MX-Linux & Hardware",
        "command": "inxi -Fxz",
        "description": "Informe detallado de CPU, GPU, placa base, RAM, discos, red y versión del Kernel/SO.",
        "tags": ["inxi", "hardware", "sistema", "mx-linux", "cpu", "gpu"],
        "params": []
    },
    {
        "id": "mx_pci_devices",
        "title": "Listar dispositivos PCI y controladores (lspci)",
        "category": "MX-Linux & Hardware",
        "command": "lspci -nnk | grep -iA3 {tipo}",
        "description": "Muestra los dispositivos PCI (GPU, red, Wi-Fi) y los controladores activos.",
        "tags": ["lspci", "pci", "driver", "vga", "network", "hardware"],
        "params": [
            {"name": "tipo", "default": "vga", "description": "Filtro (ej. vga, network, audio, wireless)"}
        ]
    },
    {
        "id": "mx_kernel_version",
        "title": "Mostrar versión del Kernel y arquitectura",
        "category": "MX-Linux & Hardware",
        "command": "uname -srm",
        "description": "Muestra el nombre del kernel, la versión actual y la arquitectura de CPU (x86_64).",
        "tags": ["uname", "kernel", "mx-linux", "arquitectura", "sistema"],
        "params": []
    }
]


DEFAULT_COMMANDS_PT: List[Dict[str, Any]] = [
    # --- REDE & SSH ---
    {
        "id": "net_ports",
        "title": "Mostrar portas de rede em escuta",
        "category": "Rede & SSH",
        "command": "sudo ss -tulpn",
        "description": "Lista todos os sockets/portas TCP e UDP em escuta com seus processos e PID.",
        "tags": ["netstat", "ss", "portas", "listening", "rede", "network"],
        "params": []
    },
    {
        "id": "net_ip_addr",
        "title": "Mostrar endereços IP das interfaces",
        "category": "Rede & SSH",
        "command": "ip -br a",
        "description": "Exibe de forma resumida os endereços IP atribuídos a cada interface de rede.",
        "tags": ["ip", "ifconfig", "interfaces", "endereco", "rede"],
        "params": []
    },
    {
        "id": "net_ping",
        "title": "Executar ping em endereço IP ou domínio",
        "category": "Rede & SSH",
        "command": "ping -c {quantidade} {host}",
        "description": "Testa a conectividade de rede enviando pacotes ICMP.",
        "tags": ["ping", "icmp", "conectividade", "rede"],
        "params": [
            {"name": "quantidade", "default": "4", "description": "Número de pacotes a enviar"},
            {"name": "host", "default": "8.8.8.8", "description": "Endereço IP ou domínio"}
        ]
    },
    {
        "id": "net_scp",
        "title": "Copiar arquivo via SCP para servidor remoto",
        "category": "Rede & SSH",
        "command": "scp -P {porta} {arquivo_local} {usuario}@{host_remoto}:{caminho_remoto}",
        "description": "Transfere com segurança um arquivo local para um host SSH remoto.",
        "tags": ["scp", "ssh", "copiar", "transferencia", "remoto"],
        "params": [
            {"name": "porta", "default": "22", "description": "Porta SSH do servidor remoto"},
            {"name": "arquivo_local", "default": "./documento.txt", "description": "Arquivo local a enviar"},
            {"name": "usuario", "default": "root", "description": "Nome de usuário remoto"},
            {"name": "host_remoto", "default": "192.168.1.100", "description": "IP ou domínio do servidor"},
            {"name": "caminho_remoto", "default": "~/destination/", "description": "Pasta de destino no servidor"}
        ]
    },
    {
        "id": "net_rsync",
        "title": "Sincronizar pasta via Rsync (com progresso)",
        "category": "Rede & SSH",
        "command": "rsync -avz --progress -e 'ssh -p {porta}' {origem} {usuario}@{host_remoto}:{destino}",
        "description": "Sincroniza arquivos e pastas locais para um servidor remoto exibindo o progresso.",
        "tags": ["rsync", "sync", "backup", "ssh", "transferencia"],
        "params": [
            {"name": "porta", "default": "22", "description": "Porta SSH"},
            {"name": "origem", "default": "./pasta/", "description": "Pasta local a sincronizar"},
            {"name": "usuario", "default": "user", "description": "Usuário remoto"},
            {"name": "host_remoto", "default": "192.168.1.50", "description": "IP do servidor remoto"},
            {"name": "destino", "default": "/backup/", "description": "Caminho de destino remoto"}
        ]
    },
    {
        "id": "net_ssh_copy_key",
        "title": "Copiar chave SSH para acesso sem senha",
        "category": "Rede & SSH",
        "command": "ssh-copy-id -p {porta} {usuario}@{host_remoto}",
        "description": "Instala sua chave pública SSH no servidor remoto para login sem senha.",
        "tags": ["ssh", "chave", "key", "pubkey", "ssh-copy-id"],
        "params": [
            {"name": "porta", "default": "22", "description": "Porta SSH"},
            {"name": "usuario", "default": "user", "description": "Usuário remoto"},
            {"name": "host_remoto", "default": "192.168.1.100", "description": "IP ou hostname remoto"}
        ]
    },
    {
        "id": "net_curl_headers",
        "title": "Verificar cabeçalhos HTTP de um site",
        "category": "Rede & SSH",
        "command": "curl -I -L {url}",
        "description": "Mostra apenas os cabeçalhos HTTP de resposta (status, servidor, cookies, redirecionamentos).",
        "tags": ["curl", "http", "headers", "web", "url"],
        "params": [
            {"name": "url", "default": "https://example.com", "description": "URL do site a verificar"}
        ]
    },

    # --- ARQUIVOS & COMPACTAÇÃO ---
    {
        "id": "archive_tar_gz_create",
        "title": "Criar arquivo compactado .tar.gz",
        "category": "Arquivos & Compactação",
        "command": "tar -czvf {nome_arquivo}.tar.gz {alvo}",
        "description": "Cria um arquivo tar compactado com gzip contendo a pasta ou arquivos informados.",
        "tags": ["tar", "gzip", "compactar", "arquivo"],
        "params": [
            {"name": "nome_arquivo", "default": "backup_files", "description": "Nome do arquivo sem extensão"},
            {"name": "alvo", "default": "./documentos", "description": "Pasta ou arquivo a compactar"}
        ]
    },
    {
        "id": "archive_tar_gz_extract",
        "title": "Extrair arquivo .tar.gz",
        "category": "Arquivos & Compactação",
        "command": "tar -xzvf {arquivo}.tar.gz -C {pasta_destino}",
        "description": "Extrai o conteúdo de um arquivo .tar.gz na pasta especificada.",
        "tags": ["tar", "gzip", "extrair", "descompactar"],
        "params": [
            {"name": "arquivo", "default": "arquivo", "description": "Nome do arquivo (sem .tar.gz)"},
            {"name": "pasta_destino", "default": ".", "description": "Pasta de destino"}
        ]
    },
    {
        "id": "file_find_by_name",
        "title": "Buscar arquivos por nome recursivamente",
        "category": "Arquivos & Compactação",
        "command": "find {caminho} -name \"{padrao}\" 2>/dev/null",
        "description": "Procura recursivamente todos os arquivos cujo nome corresponda ao padrão informado.",
        "tags": ["find", "buscar", "arquivo", "padrao"],
        "params": [
            {"name": "caminho", "default": ".", "description": "Diretório inicial"},
            {"name": "padrao", "default": "*.log", "description": "Padrão de nome (ex. *.txt, *.log, *config*)"}
        ]
    },
    {
        "id": "file_find_large",
        "title": "Encontrar arquivos maiores que um tamanho",
        "category": "Arquivos & Compactação",
        "command": "find {caminho} -type f -size +{tamanho_mb}M -exec ls -lh {} + 2>/dev/null",
        "description": "Lista arquivos individuais que excedem o tamanho mínimo em megabytes.",
        "tags": ["find", "grandes", "espaco", "tamanho"],
        "params": [
            {"name": "caminho", "default": "/", "description": "Caminho a analisar"},
            {"name": "tamanho_mb", "default": "100", "description": "Tamanho mínimo em megabytes (MB)"}
        ]
    },
    {
        "id": "file_grep_text",
        "title": "Buscar texto dentro de arquivos recursivamente",
        "category": "Arquivos & Compactação",
        "command": "grep -rnw \"{texto}\" {diretorio}",
        "description": "Procura a sequência de texto especificada em todos os arquivos do diretório.",
        "tags": ["grep", "texto", "buscar", "arquivos"],
        "params": [
            {"name": "texto", "default": "ERROR", "description": "Palavra ou frase a procurar"},
            {"name": "diretorio", "default": "./", "description": "Diretório onde pesquisar"}
        ]
    },
    {
        "id": "file_symlink",
        "title": "Criar um link simbólico (Symlink)",
        "category": "Arquivos & Compactação",
        "command": "ln -s {caminho_original} {nome_link}",
        "description": "Cria um link simbólico apontando para um arquivo ou pasta existente.",
        "tags": ["ln", "symlink", "link"],
        "params": [
            {"name": "caminho_original", "default": "/var/log/syslog", "description": "Caminho do arquivo ou pasta original"},
            {"name": "nome_link", "default": "./syslog_link", "description": "Nome do link a criar"}
        ]
    },

    # --- SISTEMA & PROCESSOS ---
    {
        "id": "sys_top_procs",
        "title": "Mostrar processos com maior uso de CPU",
        "category": "Sistema & Processos",
        "command": "ps aux --sort=-%cpu | head -n {linhas}",
        "description": "Lista processos em execução ordenados pelo uso percentual de CPU.",
        "tags": ["ps", "cpu", "processos", "top", "recursos"],
        "params": [
            {"name": "linhas", "default": "10", "description": "Número de linhas a exibir"}
        ]
    },
    {
        "id": "sys_mem_procs",
        "title": "Mostrar processos com maior uso de RAM",
        "category": "Sistema & Processos",
        "command": "ps aux --sort=-%mem | head -n {linhas}",
        "description": "Lista processos ordenados pelo consumo de memória RAM.",
        "tags": ["ps", "ram", "memoria", "processos", "recursos"],
        "params": [
            {"name": "linhas", "default": "10", "description": "Número de linhas a exibir"}
        ]
    },
    {
        "id": "sys_systemctl_status",
        "title": "Verificar status de um serviço Systemd",
        "category": "Sistema & Processos",
        "command": "systemctl status {servico}",
        "description": "Mostra o estado atual, logs recentes e inicialização automática de um serviço.",
        "tags": ["systemd", "systemctl", "servico", "status", "daemon"],
        "params": [
            {"name": "servico", "default": "ssh", "description": "Nome do serviço (ex. ssh, nginx, apache2, docker)"}
        ]
    },
    {
        "id": "sys_systemctl_restart",
        "title": "Reiniciar um serviço Systemd",
        "category": "Sistema & Processos",
        "command": "sudo systemctl restart {servico}",
        "description": "Reinicia imediatamente o serviço Systemd especificado.",
        "tags": ["systemctl", "restart", "servico", "reiniciar"],
        "params": [
            {"name": "servico", "default": "ssh", "description": "Nome do serviço a reiniciar"}
        ]
    },
    {
        "id": "sys_journalctl_service",
        "title": "Acompanhar logs de um serviço em tempo real",
        "category": "Sistema & Processos",
        "command": "sudo journalctl -u {servico} -f -n {linhas}",
        "description": "Exibe os logs recentes de um serviço Systemd e acompanha novas entradas ao vivo.",
        "tags": ["journalctl", "log", "systemd", "follow", "servico"],
        "params": [
            {"name": "servico", "default": "ssh", "description": "Nome do serviço"},
            {"name": "linhas", "default": "50", "description": "Número de linhas recentes"}
        ]
    },
    {
        "id": "sys_kill_process_name",
        "title": "Encerrar todos os processos com um nome",
        "category": "Sistema & Processos",
        "command": "sudo pkill -f {nome_processo}",
        "description": "Envia sinal de encerramento a todos os processos correspondentes ao padrão.",
        "tags": ["kill", "pkill", "processo", "encerrar"],
        "params": [
            {"name": "nome_processo", "default": "firefox", "description": "Nome ou padrão do processo"}
        ]
    },

    # --- DISCOS & ARMAZENAMENTO ---
    {
        "id": "disk_space_df",
        "title": "Mostrar espaço livre nos discos (df)",
        "category": "Discos & Armazenamento",
        "command": "df -h -T",
        "description": "Exibe o espaço total, usado e disponível em todos os sistemas de arquivos montados.",
        "tags": ["df", "discos", "espaco", "armazenamento"],
        "params": []
    },
    {
        "id": "disk_partitions_lsblk",
        "title": "Listar discos e partições (lsblk)",
        "category": "Discos & Armazenamento",
        "command": "lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINT,LABEL",
        "description": "Exibe em árvore os dispositivos de armazenamento, partições e pontos de montagem.",
        "tags": ["lsblk", "particoes", "discos", "block"],
        "params": []
    },
    {
        "id": "disk_folder_usage",
        "title": "Mostrar tamanho das subpastas principais",
        "category": "Discos & Armazenamento",
        "command": "du -h --max-depth=1 {caminho} 2>/dev/null | sort -hr",
        "description": "Calcula o uso total de disco de cada subpasta dentro do diretório informado.",
        "tags": ["du", "tamanho", "pastas", "espaco"],
        "params": [
            {"name": "caminho", "default": ".", "description": "Pasta a analisar"}
        ]
    },
    {
        "id": "disk_mount_device",
        "title": "Montar uma partição ou dispositivo externo",
        "category": "Discos & Armazenamento",
        "command": "sudo mount {dispositivo} {ponto_montagem}",
        "description": "Monta uma partição de disco ou pen drive USB em um diretório do sistema.",
        "tags": ["mount", "montar", "disco", "usb"],
        "params": [
            {"name": "dispositivo", "default": "/dev/sdb1", "description": "Dispositivo a montar (ex. /dev/sdb1)"},
            {"name": "ponto_montagem", "default": "/mnt/usb", "description": "Diretório de destino"}
        ]
    },

    # --- USUÁRIOS & PERMISSÕES ---
    {
        "id": "user_chmod_recursive",
        "title": "Alterar permissões de arquivos e pastas recursivamente",
        "category": "Usuários & Permissões",
        "command": "chmod -R {permissoes} {caminho}",
        "description": "Altera permissões de leitura/escrita/execução em todos os arquivos e subpastas.",
        "tags": ["chmod", "permissoes", "755", "644"],
        "params": [
            {"name": "permissoes", "default": "755", "description": "Notação octal (ex. 755, 644, 700)"},
            {"name": "caminho", "default": "./pasta", "description": "Caminho alvo"}
        ]
    },
    {
        "id": "user_chown_recursive",
        "title": "Alterar proprietário e grupo recursivamente",
        "category": "Usuários & Permissões",
        "command": "sudo chown -R {usuario}:{grupo} {caminho}",
        "description": "Atribui a propriedade de um arquivo ou diretório completo a um usuário e grupo.",
        "tags": ["chown", "proprietario", "usuario", "grupo"],
        "params": [
            {"name": "usuario", "default": "$USER", "description": "Usuário proprietário"},
            {"name": "grupo", "default": "$USER", "description": "Grupo proprietário"},
            {"name": "caminho", "default": "./pasta", "description": "Diretório alvo"}
        ]
    },
    {
        "id": "user_add_sudo",
        "title": "Adicionar usuário existente ao grupo Sudo/Admin",
        "category": "Usuários & Permissões",
        "command": "sudo usermod -aG sudo {usuario}",
        "description": "Concede privilégios sudo a um usuário existente do sistema.",
        "tags": ["usermod", "sudo", "usuarios", "admin"],
        "params": [
            {"name": "usuario", "default": "novousuario", "description": "Nome do usuário"}
        ]
    },

    # --- PACOTES APT ---
    {
        "id": "apt_update_upgrade",
        "title": "Atualizar lista de pacotes e sistema APT",
        "category": "Pacotes APT",
        "command": "sudo apt update && sudo apt upgrade -y",
        "description": "Atualiza os índices Debian/MX-Linux e atualiza os pacotes instalados.",
        "tags": ["apt", "update", "upgrade", "atualizar", "pacotes"],
        "params": []
    },
    {
        "id": "apt_search_pkg",
        "title": "Pesquisar pacote nos repositórios APT",
        "category": "Pacotes APT",
        "command": "apt search {pacote}",
        "description": "Pesquisa pacotes disponíveis cujo nome ou descrição corresponda ao termo informado.",
        "tags": ["apt", "search", "pesquisar", "pacote"],
        "params": [
            {"name": "pacote", "default": "htop", "description": "Nome ou palavra-chave do pacote"}
        ]
    },
    {
        "id": "apt_install_pkg",
        "title": "Instalar um novo pacote via APT",
        "category": "Pacotes APT",
        "command": "sudo apt install -y {pacote}",
        "description": "Baixa e instala o pacote especificado junto com suas dependências.",
        "tags": ["apt", "install", "pacote", "instalar"],
        "params": [
            {"name": "pacote", "default": "curl", "description": "Nome exato do pacote a instalar"}
        ]
    },
    {
        "id": "apt_autoremove",
        "title": "Remover pacotes não utilizados e limpar cache APT",
        "category": "Pacotes APT",
        "command": "sudo apt autoremove -y && sudo apt clean",
        "description": "Remove dependências órfãs e limpa o cache de arquivos .deb.",
        "tags": ["apt", "autoremove", "clean", "limpar", "cache"],
        "params": []
    },

    # --- GIT ---
    {
        "id": "git_status_short",
        "title": "Status resumido do Git",
        "category": "Git",
        "command": "git status -sb",
        "description": "Mostra o estado do repositório Git em formato curto incluindo a branch atual.",
        "tags": ["git", "status", "branch", "vcs"],
        "params": []
    },
    {
        "id": "git_log_pretty",
        "title": "Histórico gráfico do Git em uma linha",
        "category": "Git",
        "command": "git log --oneline --graph --decorate -n {limite}",
        "description": "Exibe os commits recentes em um formato gráfico compacto.",
        "tags": ["git", "log", "commit", "historico", "graph"],
        "params": [
            {"name": "limite", "default": "15", "description": "Número de commits recentes"}
        ]
    },
    {
        "id": "git_commit_all",
        "title": "Adicionar todas as alterações e fazer Commit",
        "category": "Git",
        "command": "git add . && git commit -m \"{mensagem}\"",
        "description": "Adiciona todos os arquivos modificados e cria um novo commit com a mensagem informada.",
        "tags": ["git", "commit", "add", "salvar"],
        "params": [
            {"name": "mensagem", "default": "Atualização dos arquivos de configuração", "description": "Mensagem descritiva do commit"}
        ]
    },
    {
        "id": "git_undo_last_commit",
        "title": "Desfazer último commit mantendo as alterações",
        "category": "Git",
        "command": "git reset --soft HEAD~1",
        "description": "Reverte o último commit mantendo os arquivos modificados no diretório de trabalho.",
        "tags": ["git", "reset", "desfazer", "commit", "soft"],
        "params": []
    },

    # --- MX-LINUX & HARDWARE ---
    {
        "id": "mx_hardware_info",
        "title": "Relatório completo de hardware do sistema (inxi)",
        "category": "MX-Linux & Hardware",
        "command": "inxi -Fxz",
        "description": "Relatório detalhado de CPU, GPU, placa-mãe, RAM, discos, rede e versão do Kernel/SO.",
        "tags": ["inxi", "hardware", "sistema", "mx-linux", "cpu", "gpu"],
        "params": []
    },
    {
        "id": "mx_pci_devices",
        "title": "Listar dispositivos PCI e drivers (lspci)",
        "category": "MX-Linux & Hardware",
        "command": "lspci -nnk | grep -iA3 {tipo}",
        "description": "Mostra os dispositivos PCI (GPU, rede, Wi-Fi) e seus drivers ativos no kernel.",
        "tags": ["lspci", "pci", "driver", "vga", "network", "hardware"],
        "params": [
            {"name": "tipo", "default": "vga", "description": "Filtro (ex. vga, network, audio, wireless)"}
        ]
    },
    {
        "id": "mx_kernel_version",
        "title": "Mostrar versão do Kernel e arquitetura",
        "category": "MX-Linux & Hardware",
        "command": "uname -srm",
        "description": "Exibe o nome do kernel, a versão atual e a arquitetura da CPU (x86_64).",
        "tags": ["uname", "kernel", "mx-linux", "arquitetura", "sistema"],
        "params": []
    }
]


DEFAULT_COMMANDS_DE: List[Dict[str, Any]] = [
    # --- NETZWERK & SSH ---
    {
        "id": "net_ports",
        "title": "Offene Netzwerk-Ports anzeigen",
        "category": "Netzwerk & SSH",
        "command": "sudo ss -tulpn",
        "description": "Listet alle lauschenden TCP- und UDP-Sockets/Ports samt Prozessen und PID auf.",
        "tags": ["netstat", "ss", "ports", "listening", "netzwerk", "network"],
        "params": []
    },
    {
        "id": "net_ip_addr",
        "title": "IP-Adressen der Netzwerkschnittstellen anzeigen",
        "category": "Netzwerk & SSH",
        "command": "ip -br a",
        "description": "Zeigt die zugewiesenen IP-Adressen jeder Netzwerkschnittstelle kompakt an.",
        "tags": ["ip", "ifconfig", "interfaces", "adresse", "netzwerk"],
        "params": []
    },
    {
        "id": "net_ping",
        "title": "IP-Adresse oder Domain anpingen",
        "category": "Netzwerk & SSH",
        "command": "ping -c {anzahl} {host}",
        "description": "Prüft die Netzwerkverbindung durch Senden von ICMP-Paketen.",
        "tags": ["ping", "icmp", "verbindung", "netzwerk"],
        "params": [
            {"name": "anzahl", "default": "4", "description": "Anzahl der zu sendenden Pakete"},
            {"name": "host", "default": "8.8.8.8", "description": "IP-Adresse oder Domainname"}
        ]
    },
    {
        "id": "net_scp",
        "title": "Datei per SCP auf einen Remote-Server kopieren",
        "category": "Netzwerk & SSH",
        "command": "scp -P {port} {lokale_datei} {benutzer}@{remote_host}:{zielpfad}",
        "description": "Überträgt eine lokale Datei sicher auf einen entfernten SSH-Server.",
        "tags": ["scp", "ssh", "kopieren", "transfer", "remote"],
        "params": [
            {"name": "port", "default": "22", "description": "SSH-Port des Remote-Servers"},
            {"name": "lokale_datei", "default": "./dokument.txt", "description": "Lokale Datei zum Hochladen"},
            {"name": "benutzer", "default": "root", "description": "Entfernter Benutzername"},
            {"name": "remote_host", "default": "192.168.1.100", "description": "IP oder Domain des Servers"},
            {"name": "zielpfad", "default": "~/destination/", "description": "Zielverzeichnis auf dem Server"}
        ]
    },
    {
        "id": "net_rsync",
        "title": "Ordner per Rsync synchronisieren (mit Fortschritt)",
        "category": "Netzwerk & SSH",
        "command": "rsync -avz --progress -e 'ssh -p {port}' {quelle} {benutzer}@{remote_host}:{ziel}",
        "description": "Synchronisiert lokale Dateien und Ordner mit Fortschrittsanzeige auf einen Remote-Server.",
        "tags": ["rsync", "sync", "backup", "ssh", "transfer"],
        "params": [
            {"name": "port", "default": "22", "description": "SSH-Port"},
            {"name": "quelle", "default": "./ordner/", "description": "Lokaler Quellordner"},
            {"name": "benutzer", "default": "user", "description": "Remote-Benutzername"},
            {"name": "remote_host", "default": "192.168.1.50", "description": "IP des Remote-Servers"},
            {"name": "ziel", "default": "/backup/", "description": "Entfernter Zielpfad"}
        ]
    },
    {
        "id": "net_ssh_copy_key",
        "title": "SSH-Schlüssel für Login ohne Passwort kopieren",
        "category": "Netzwerk & SSH",
        "command": "ssh-copy-id -p {port} {benutzer}@{remote_host}",
        "description": "Installiert deinen öffentlichen SSH-Schlüssel auf dem Remote-Server.",
        "tags": ["ssh", "key", "schluessel", "pubkey", "ssh-copy-id"],
        "params": [
            {"name": "port", "default": "22", "description": "SSH-Port"},
            {"name": "benutzer", "default": "user", "description": "Remote-Benutzername"},
            {"name": "remote_host", "default": "192.168.1.100", "description": "Remote-IP oder Hostname"}
        ]
    },
    {
        "id": "net_curl_headers",
        "title": "HTTP-Antwortheader einer Website prüfen",
        "category": "Netzwerk & SSH",
        "command": "curl -I -L {url}",
        "description": "Zeigt nur die HTTP-Header (Status, Server, Cookies, Weiterleitungen) an.",
        "tags": ["curl", "http", "headers", "web", "url"],
        "params": [
            {"name": "url", "default": "https://example.com", "description": "Zu prüfende Website-URL"}
        ]
    },

    # --- DATEIEN & ARCHIVE ---
    {
        "id": "archive_tar_gz_create",
        "title": "Komprimiertes .tar.gz-Archiv erstellen",
        "category": "Dateien & Archive",
        "command": "tar -czvf {archivname}.tar.gz {zielpfad}",
        "description": "Erstellt ein gzip-komprimiertes tar-Archiv des angegebenen Ordners oder der Dateien.",
        "tags": ["tar", "gzip", "komprimieren", "archiv"],
        "params": [
            {"name": "archivname", "default": "backup_files", "description": "Archivname ohne Endung"},
            {"name": "zielpfad", "default": "./dokumente", "description": "Zu archivierender Ordner oder Datei"}
        ]
    },
    {
        "id": "archive_tar_gz_extract",
        "title": ".tar.gz-Archiv entpacken",
        "category": "Dateien & Archive",
        "command": "tar -xzvf {archivdatei}.tar.gz -C {zielordner}",
        "description": "Entpackt den Inhalt eines .tar.gz-Archivs in das angegebene Verzeichnis.",
        "tags": ["tar", "gzip", "entpacken", "archiv"],
        "params": [
            {"name": "archivdatei", "default": "archiv", "description": "Archivname (ohne .tar.gz)"},
            {"name": "zielordner", "default": ".", "description": "Zielordner für das Entpacken"}
        ]
    },
    {
        "id": "file_find_by_name",
        "title": "Dateien rekursiv nach Namen suchen",
        "category": "Dateien & Archive",
        "command": "find {pfad} -name \"{muster}\" 2>/dev/null",
        "description": "Sucht rekursiv alle Dateien, deren Name dem angegebenen Muster entspricht.",
        "tags": ["find", "suchen", "datei", "muster"],
        "params": [
            {"name": "pfad", "default": ".", "description": "Startverzeichnis für die Suche"},
            {"name": "muster", "default": "*.log", "description": "Namensmuster (z.B. *.txt, *.log, *config*)"}
        ]
    },
    {
        "id": "file_find_large",
        "title": "Dateien größer als eine bestimmte Größe finden",
        "category": "Dateien & Archive",
        "command": "find {pfad} -type f -size +{groesse_mb}M -exec ls -lh {} + 2>/dev/null",
        "description": "Listet einzelne Dateien auf, die größer als die angegebene Größe in Megabyte sind.",
        "tags": ["find", "gross", "speicher", "groesse"],
        "params": [
            {"name": "pfad", "default": "/", "description": "Zu durchsuchender Pfad"},
            {"name": "groesse_mb", "default": "100", "description": "Mindestgröße in Megabyte (MB)"}
        ]
    },
    {
        "id": "file_grep_text",
        "title": "Text rekursiv in Dateien suchen",
        "category": "Dateien & Archive",
        "command": "grep -rnw \"{suchtext}\" {verzeichnis}",
        "description": "Sucht den angegebenen Text in allen Dateien eines Verzeichnisbaums.",
        "tags": ["grep", "text", "suche", "dateien"],
        "params": [
            {"name": "suchtext", "default": "ERROR", "description": "Gesuchtes Wort oder Phrase"},
            {"name": "verzeichnis", "default": "./", "description": "Verzeichnis für die Suche"}
        ]
    },
    {
        "id": "file_symlink",
        "title": "Symbolischen Link (Symlink) erstellen",
        "category": "Dateien & Archive",
        "command": "ln -s {originalpfad} {linkname}",
        "description": "Erstellt einen symbolischen Link auf eine bestehende Datei oder ein Verzeichnis.",
        "tags": ["ln", "symlink", "link"],
        "params": [
            {"name": "originalpfad", "default": "/var/log/syslog", "description": "Pfad zur Originaldatei/-ordner"},
            {"name": "linkname", "default": "./syslog_link", "description": "Name des zu erstellenden Links"}
        ]
    },

    # --- SYSTEM & PROZESSE ---
    {
        "id": "sys_top_procs",
        "title": "Prozesse mit höchster CPU-Auslastung anzeigen",
        "category": "System & Prozesse",
        "command": "ps aux --sort=-%cpu | head -n {zeilen}",
        "description": "Listet laufende Prozesse sortiert nach prozentualer CPU-Nutzung auf.",
        "tags": ["ps", "cpu", "prozesse", "top", "ressourcen"],
        "params": [
            {"name": "zeilen", "default": "10", "description": "Anzahl der anzuzeigenden Zeilen"}
        ]
    },
    {
        "id": "sys_mem_procs",
        "title": "Prozesse mit höchstem RAM-Verbrauch anzeigen",
        "category": "System & Prozesse",
        "command": "ps aux --sort=-%mem | head -n {zeilen}",
        "description": "Listet Prozesse sortiert nach Arbeitsspeicherverbrauch (RAM) auf.",
        "tags": ["ps", "ram", "speicher", "prozesse", "ressourcen"],
        "params": [
            {"name": "zeilen", "default": "10", "description": "Anzahl der anzuzeigenden Zeilen"}
        ]
    },
    {
        "id": "sys_systemctl_status",
        "title": "Status eines Systemd-Dienstes prüfen",
        "category": "System & Prozesse",
        "command": "systemctl status {dienst}",
        "description": "Zeigt Laufstatus, letzte Protokolle und Autostart-Status eines Dienstes an.",
        "tags": ["systemd", "systemctl", "dienst", "status", "daemon"],
        "params": [
            {"name": "dienst", "default": "ssh", "description": "Dienstname (z.B. ssh, nginx, apache2, docker)"}
        ]
    },
    {
        "id": "sys_systemctl_restart",
        "title": "Systemd-Dienst neu starten",
        "category": "System & Prozesse",
        "command": "sudo systemctl restart {dienst}",
        "description": "Startet den angegebenen Systemd-Dienst sofort neu.",
        "tags": ["systemctl", "restart", "dienst", "neustart"],
        "params": [
            {"name": "dienst", "default": "ssh", "description": "Name des neu zu startenden Dienstes"}
        ]
    },
    {
        "id": "sys_journalctl_service",
        "title": "Dienst-Logs in Echtzeit verfolgen",
        "category": "System & Prozesse",
        "command": "sudo journalctl -u {dienst} -f -n {zeilen}",
        "description": "Zeigt aktuelle Protokolle eines Systemd-Dienstes und verfolgt neue Einträge live.",
        "tags": ["journalctl", "log", "systemd", "follow", "dienst"],
        "params": [
            {"name": "dienst", "default": "ssh", "description": "Dienstname"},
            {"name": "zeilen", "default": "50", "description": "Anzahl aktueller Zeilen"}
        ]
    },
    {
        "id": "sys_kill_process_name",
        "title": "Alle Prozesse mit bestimmtem Namen beenden",
        "category": "System & Prozesse",
        "command": "sudo pkill -f {prozessname}",
        "description": "Sendet ein Beendigungssignal an alle Prozesse, die zum Muster passen.",
        "tags": ["kill", "pkill", "prozess", "beenden"],
        "params": [
            {"name": "prozessname", "default": "firefox", "description": "Name oder Muster des Prozesses"}
        ]
    },

    # --- LAUFWERKE & SPEICHER ---
    {
        "id": "disk_space_df",
        "title": "Freien Speicherplatz anzeigen (df)",
        "category": "Laufwerke & Speicher",
        "command": "df -h -T",
        "description": "Zeigt gesamten, belegten und freien Speicher aller eingehängten Dateisysteme.",
        "tags": ["df", "laufwerke", "speicher", "disk", "filesystem"],
        "params": []
    },
    {
        "id": "disk_partitions_lsblk",
        "title": "Laufwerke und Partitionen auflisten (lsblk)",
        "category": "Laufwerke & Speicher",
        "command": "lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINT,LABEL",
        "description": "Zeigt Speichergeräte, Partitionen und Einhängepunkte in Baumstruktur an.",
        "tags": ["lsblk", "partitionen", "laufwerke", "block"],
        "params": []
    },
    {
        "id": "disk_folder_usage",
        "title": "Größe der Haupt-Unterordner anzeigen",
        "category": "Laufwerke & Speicher",
        "command": "du -h --max-depth=1 {pfad} 2>/dev/null | sort -hr",
        "description": "Berechnet den Speicherverbrauch jedes Unterordners im angegebenen Verzeichnis.",
        "tags": ["du", "groesse", "ordner", "speicher"],
        "params": [
            {"name": "pfad", "default": ".", "description": "Zu analysierender Ordner"}
        ]
    },
    {
        "id": "disk_mount_device",
        "title": "Partition oder externes Gerät einhängen",
        "category": "Laufwerke & Speicher",
        "command": "sudo mount {geraet} {einhangepunkt}",
        "description": "Hängt eine Festplattenpartition oder einen USB-Stick in ein Verzeichnis ein.",
        "tags": ["mount", "einhaengen", "laufwerk", "usb"],
        "params": [
            {"name": "geraet", "default": "/dev/sdb1", "description": "Gerät (z.B. /dev/sdb1)"},
            {"name": "einhangepunkt", "default": "/mnt/usb", "description": "Zielverzeichnis"}
        ]
    },

    # --- BENUTZER & RECHTE ---
    {
        "id": "user_chmod_recursive",
        "title": "Datei- und Ordnerrechte rekursiv ändern",
        "category": "Benutzer & Rechte",
        "command": "chmod -R {rechte} {pfad}",
        "description": "Ändert Lese-/Schreib-/Ausführungsrechte aller Dateien und Unterordner.",
        "tags": ["chmod", "rechte", "755", "644"],
        "params": [
            {"name": "rechte", "default": "755", "description": "Oktalwert (z.B. 755, 644, 700)"},
            {"name": "pfad", "default": "./ordner", "description": "Zielpfad"}
        ]
    },
    {
        "id": "user_chown_recursive",
        "title": "Eigentümer und Gruppe rekursiv ändern",
        "category": "Benutzer & Rechte",
        "command": "sudo chown -R {benutzer}:{gruppe} {pfad}",
        "description": "Weist einer Datei oder einem Verzeichnisbaum einen Eigentümer und eine Gruppe zu.",
        "tags": ["chown", "eigentuemer", "benutzer", "gruppe"],
        "params": [
            {"name": "benutzer", "default": "$USER", "description": "Eigentümer-Benutzername"},
            {"name": "gruppe", "default": "$USER", "description": "Eigentümer-Gruppe"},
            {"name": "pfad", "default": "./ordner", "description": "Zielverzeichnis"}
        ]
    },
    {
        "id": "user_add_sudo",
        "title": "Bestehenden Benutzer zur Sudo-Gruppe hinzufügen",
        "category": "Benutzer & Rechte",
        "command": "sudo usermod -aG sudo {benutzer}",
        "description": "Gewährt einem vorhandenen Benutzer Sudo-Administratorrechte.",
        "tags": ["usermod", "sudo", "benutzer", "admin"],
        "params": [
            {"name": "benutzer", "default": "neuerbenutzer", "description": "Benutzername"}
        ]
    },

    # --- APT-PAKETE ---
    {
        "id": "apt_update_upgrade",
        "title": "Paketliste aktualisieren und APT-System upgraden",
        "category": "APT-Pakete",
        "command": "sudo apt update && sudo apt upgrade -y",
        "description": "Aktualisiert Debian/MX-Linux-Paketquellen und aktualisiert installierte Pakete.",
        "tags": ["apt", "update", "upgrade", "pakete"],
        "params": []
    },
    {
        "id": "apt_search_pkg",
        "title": "Paket in APT-Repositories suchen",
        "category": "APT-Pakete",
        "command": "apt search {paket}",
        "description": "Durchsucht verfügbare Paketquellen nach dem angegebenen Namen oder Stichwort.",
        "tags": ["apt", "search", "suchen", "paket"],
        "params": [
            {"name": "paket", "default": "htop", "description": "Paketname oder Stichwort"}
        ]
    },
    {
        "id": "apt_install_pkg",
        "title": "Neues Paket über APT installieren",
        "category": "APT-Pakete",
        "command": "sudo apt install -y {paket}",
        "description": "Lädt das angegebene Paket samt Abhängigkeiten herunter und installiert es.",
        "tags": ["apt", "install", "paket", "installieren"],
        "params": [
            {"name": "paket", "default": "curl", "description": "Genauer Paketname"}
        ]
    },
    {
        "id": "apt_autoremove",
        "title": "Ungenutzte Pakete entfernen und APT-Cache leeren",
        "category": "APT-Pakete",
        "command": "sudo apt autoremove -y && sudo apt clean",
        "description": "Entfernt verwaiste Abhängigkeiten und löscht zwischengespeicherte .deb-Dateien.",
        "tags": ["apt", "autoremove", "clean", "bereinigen", "cache"],
        "params": []
    },

    # --- GIT ---
    {
        "id": "git_status_short",
        "title": "Kompakter Git-Status",
        "category": "Git",
        "command": "git status -sb",
        "description": "Zeigt den Git-Repository-Status kompakt samt aktivem Branch an.",
        "tags": ["git", "status", "branch", "vcs"],
        "params": []
    },
    {
        "id": "git_log_pretty",
        "title": "Einzeiliges grafisches Git-Log",
        "category": "Git",
        "command": "git log --oneline --graph --decorate -n {limit}",
        "description": "Zeigt den aktuellen Commit-Verlauf in einer kompakten Baumdarstellung.",
        "tags": ["git", "log", "commit", "verlauf", "graph"],
        "params": [
            {"name": "limit", "default": "15", "description": "Anzahl anzuzeigender Commits"}
        ]
    },
    {
        "id": "git_commit_all",
        "title": "Alle Änderungen stagen und committen",
        "category": "Git",
        "command": "git add . && git commit -m \"{nachricht}\"",
        "description": "Fügt alle geänderten Dateien hinzu und erstellt einen neuen Commit.",
        "tags": ["git", "commit", "add", "speichern"],
        "params": [
            {"name": "nachricht", "default": "Konfigurationsdateien aktualisiert", "description": "Beschreibende Commit-Nachricht"}
        ]
    },
    {
        "id": "git_undo_last_commit",
        "title": "Letzten Commit rückgängig machen (Änderungen behalten)",
        "category": "Git",
        "command": "git reset --soft HEAD~1",
        "description": "Setzt HEAD um einen Commit zurück und behält alle Änderungen im Arbeitsverzeichnis.",
        "tags": ["git", "reset", "rueckgaengig", "commit", "soft"],
        "params": []
    },

    # --- MX-LINUX & HARDWARE ---
    {
        "id": "mx_hardware_info",
        "title": "Vollständiger System-Hardwarebericht (inxi)",
        "category": "MX-Linux & Hardware",
        "command": "inxi -Fxz",
        "description": "Ausführlicher Bericht über CPU, GPU, Mainboard, RAM, Laufwerke, Netzwerk und Kernel/OS.",
        "tags": ["inxi", "hardware", "system", "mx-linux", "cpu", "gpu"],
        "params": []
    },
    {
        "id": "mx_pci_devices",
        "title": "PCI-Geräte und Treiber auflisten (lspci)",
        "category": "MX-Linux & Hardware",
        "command": "lspci -nnk | grep -iA3 {typ}",
        "description": "Zeigt PCI-Geräte (Grafikkarte, Netzwerk, WLAN) und ihre aktiven Kernel-Treiber an.",
        "tags": ["lspci", "pci", "treiber", "driver", "vga", "network"],
        "params": [
            {"name": "typ", "default": "vga", "description": "Filter (z.B. vga, network, audio, wireless)"}
        ]
    },
    {
        "id": "mx_kernel_version",
        "title": "Kernel-Version und CPU-Architektur anzeigen",
        "category": "MX-Linux & Hardware",
        "command": "uname -srm",
        "description": "Zeigt Kernel-Name, aktuelle Version und CPU-Architektur (x86_64) an.",
        "tags": ["uname", "kernel", "mx-linux", "architektur", "system"],
        "params": []
    }
]


EXTRA_DEFAULT_COMMANDS: Dict[str, List[Dict[str, Any]]] = {
    "fr": DEFAULT_COMMANDS_FR,
    "es": DEFAULT_COMMANDS_ES,
    "pt": DEFAULT_COMMANDS_PT,
    "de": DEFAULT_COMMANDS_DE,
}

