# CMDHELPER - Assistant Interactif de Commandes Shell pour Console et SSH (MX-Linux / Debian)

[🇮🇹 Italiano](README.md) | [🇬🇧 English](README.en.md) | 🇫🇷 **Français** | [🇪🇸 Español](README.es.md) | [🇵🇹 Português](README.pt.md) | [🇩🇪 Deutsch](README.de.md)

**CMDHELPER** est une application terminale TUI (Terminal User Interface) légère et très rapide conçue pour MX-Linux et tout système Linux basé sur Debian, idéale pour la console locale ou les sessions **SSH**.

Elle permet de mémoriser, organiser, parcourir, rechercher, paramétrer et exécuter rapidement des commandes shell sans avoir à retenir toute la syntaxe ou à parcourir indéfiniment l'historique du terminal.

---

## 🌟 Fonctionnalités Principales

- 🚀 **Zéro dépendance externe** : Développé en Python 3 pur (`curses`, `json`, `subprocess`). Fonctionne immédiatement sur n'importe quel serveur Linux/SSH sans installer de bibliothèques tierces ni d'environnement virtuel.
- 🌍 **Multilingue (6 langues : IT, EN, FR, ES, PT, DE)** : Détecte automatiquement la langue du système (`LANG` / `LC_ALL`), permet de choisir la langue dans la TUI avec **`l`** (via une fenêtre de sélection enregistrée dans `commands.json`), ou de la forcer en CLI avec `--lang it|en|fr|es|pt|de`.
- 🔍 **Recherche instantanée** : Appuyez sur `/` ou `s` pour filtrer les commandes par titre, syntaxe, description, catégorie ou tags.
- 📋 **Saisie guidée des paramètres et valeurs par défaut** : Détecte automatiquement les paramètres `{paramètre}`, permet de définir des valeurs par défaut et des descriptions optionnelles directement depuis la TUI (`a` / `m`), puis affiche une boîte de dialogue avant exécution.
- ↕️ **Réorganisation interactive, clonage et gestion des catégories** : Réorganisez les commandes d'un groupe — ainsi que les catégories elles-mêmes — avec **`ESPACE`** + flèches haut/bas. Clonez rapidement une commande avec **`y`** pour la modifier ensuite avec `m`. Créez, renommez et supprimez des catégories depuis le panneau Catégories.
- ✏️ **Édition rapide à la volée** : Appuyez sur `e` pour ajuster librement la ligne de commande finale avant exécution.
- 📂 **Prise en charge de `cd` persistant** : Exécuter une commande `cd` dans CMDHELPER met à jour le répertoire courant pour les commandes suivantes *et* change automatiquement le répertoire de votre shell parent à la sortie (via les fonctions wrapper installées par `install.sh`).
- 💾 **Base de données JSON portable** : Stockée dans `~/.config/cmdhelper/commands.json` (respecte `XDG_CONFIG_HOME`) avec écriture atomique. Facile à sauvegarder ou partager entre serveurs.
- 🌐 **Pré-rempli avec 37 commandes utiles** :
  - **Custom** (affichée par défaut au démarrage, suivie de **Toutes les commandes**)
  - Réseau & SSH (`ss`, `ip`, `scp`, `rsync`, `ping`, `ssh-copy-id`, `curl`)
  - Fichiers & Archives (`tar.gz`, `find`, `grep`, `ln -s`)
  - Système & Processus (`ps`, `systemctl`, `journalctl`, `pkill`)
  - Disques & Stockage (`df`, `lsblk`, `du`, `mount`)
  - Utilisateurs & Permissions (`chmod -R`, `chown -R`, `usermod`)
  - Paquets APT (`apt update/upgrade`, `apt search/install`, `autoremove`)
  - Git (`status`, `log --graph`, `commit`, `reset --soft`)
  - MX-Linux & Matériel (`inxi`, `lspci`, `uname`)

---

## 📦 Installation Rapide

Exécutez le script d'installation inclus :

```bash
./install.sh
```

Le script installe `cmdhelper` dans `~/.local/bin` (ou `/usr/local/bin` en tant que `root`) et configure les fonctions shell `cmdhelper` et **`ch`** dans `~/.bashrc` et `~/.zshrc` (activant le changement de répertoire persistant avec `cd`).

Rechargez votre profil shell pour l'activer immédiatement :

```bash
source ~/.bashrc
```

---

## ⌨️ Utilisation

### 1. Interface Graphique Terminal (TUI)

Pour lancer l'interface interactive :

```bash
cmdhelper
# ou avec la commande courte
ch
# forcer une langue pour cette session (it, en, fr, es, pt, de)
ch --lang fr
ch --lang en
```

#### Raccourcis clavier dans la TUI

| Touche | Action |
| :--- | :--- |
| **`HAUT` / `BAS`** ou **`k` / `j`** | Parcourir les commandes ou les catégories |
| **`TAB`** / **`GAUCHE` / `DROITE`** | Basculer entre le panneau Catégories et la liste des Commandes |
| **`/`** ou **`s`** | Activer la recherche en temps réel |
| **`ENTRÉE`** | Ouvrir la saisie des paramètres (si présents) et exécuter la commande |
| **`e`** | Édition rapide de la commande brute avant exécution |
| **`a`** | Ajouter une nouvelle commande (ou créer une catégorie dans le panneau Catégories) |
| **`m`** | Modifier la commande sélectionnée (ou renommer la catégorie dans le panneau Catégories) |
| **`y`** | Cloner la commande sélectionnée juste en dessous (avec tags et valeurs par défaut, prête à éditer avec `m`) |
| **`d`** ou **`SUPPR`** | Supprimer la commande sélectionnée (ou supprimer la catégorie en choisissant de déplacer ses commandes vers `Custom` ou de tout supprimer) |
| **`ESPACE`** | Réorganiser la commande ou la catégorie sélectionnée (`HAUT`/`BAS` pour déplacer, `ESPACE` pour fixer, `ÉCHAP` pour annuler) |
| **`l`** | Ouvrir la fenêtre de sélection de langue (`IT`, `EN`, `FR`, `ES`, `PT`, `DE`) |
| **`c`** | Ouvrir `~/.config/cmdhelper/commands.json` dans `nano` |
| **`?`** ou **`h`** | Afficher l'écran d'aide et des raccourcis |
| **`q`** ou **`ÉCHAP`** | Quitter CMDHELPER (ou annuler recherche/réordre/fenêtre) |

---

### 2. Mode Ligne de Commande (CLI Direct)

Vous pouvez également utiliser CMDHELPER directement depuis le terminal sans ouvrir la TUI :

- **Rechercher des commandes enregistrées :**
  ```bash
  ch search ping
  ```

- **Lister toutes les commandes enregistrées par catégorie :**
  ```bash
  ch list
  ```

- **Ajouter une nouvelle commande personnalisée :**
  ```bash
  ch add -t "Créer archive zip" -c "zip -r {archive}.zip {dossier}" -cat "Archives" -d "Compresse un dossier au format zip"
  ```

- **Afficher la version ou forcer la langue sur toute sous-commande CLI :**
  ```bash
  ch --version
  ch --lang fr list
  ch --lang en search ping
  ```

---

## 💡 Commandes Personnalisées avec Paramètres et Valeurs par Défaut

Utilisez la syntaxe `{nom_parametre}` lors de l'ajout ou de la modification d'une commande (via `a`/`m` dans la TUI, `ch add`, ou `~/.config/cmdhelper/commands.json`).

Exemple :
```bash
rsync -avz --progress -e 'ssh -p {port}' {source} {utilisateur}@{hote_distant}:{destination}
```

- Lors de l'enregistrement d'une commande contenant des paramètres dans la TUI (`a` ou `m`), CMDHELPER ouvre automatiquement la fenêtre **Paramètres** pour définir une **valeur par défaut** (`ENTRÉE`) et une **description** optionnelle (`D`) avec aperçu en direct avant sauvegarde (`S`).
- À l'exécution (`ENTRÉE`), CMDHELPER pré-remplit automatiquement ces valeurs par défaut.

---

## 🔧 Fichier de Configuration

Toutes les données (commandes, valeurs par défaut, catégories personnalisées, ordre des catégories et langue préférée) sont enregistrées au format JSON lisible dans :
`~/.config/cmdhelper/commands.json`

Vous pouvez sauvegarder ou copier `commands.json` entre différents serveurs Linux et sessions SSH.

