#!/usr/bin/env bash
# ==============================================================================
# CMDHELPER Installer Script for MX-Linux / Debian
# Installs cmdhelper executable and sets up user alias 'ch'.
# ==============================================================================

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Detect locale for installer messages (IT, FR, ES, PT, DE, default EN)
LOCALE_VAL="${CMDHELPER_LANG:-${LC_ALL:-${LC_MESSAGES:-${LANG:-}}}}"
case "${LOCALE_VAL,,}" in
    it*)
        MSG_INSTALLING="[CMDHELPER] Installazione in corso..."
        MSG_EXEC_CREATED="✓ Eseguibile creato in:"
        MSG_PATH_ADDED="✓ PATH aggiunto a"
        MSG_ALIAS_COMMENT="# Wrapper shell per CMDHELPER (supporta 'cd' persistente)"
        MSG_ALIAS_ADDED="✓ Funzioni shell 'cmdhelper' e 'ch' configurate in"
        MSG_DONE="Installazione completata con successo!"
        MSG_ACTIVATE="Per attivare subito 'ch' e il supporto 'cd' nella finestra di terminale corrente esegui:"
        MSG_LAUNCH="Dopodiché potrai avviarla semplicemente digitando:"
        MSG_OR="oppure"
        ;;
    fr*)
        MSG_INSTALLING="[CMDHELPER] Installation en cours..."
        MSG_EXEC_CREATED="✓ Exécutable créé dans :"
        MSG_PATH_ADDED="✓ PATH ajouté à"
        MSG_ALIAS_COMMENT="# Wrapper shell pour CMDHELPER (prend en charge 'cd' persistant)"
        MSG_ALIAS_ADDED="✓ Fonctions shell 'cmdhelper' et 'ch' configurées dans"
        MSG_DONE="Installation terminée avec succès !"
        MSG_ACTIVATE="Pour activer 'ch' et 'cd' persistant dans la session courante, exécutez :"
        MSG_LAUNCH="Vous pourrez ensuite le lancer en tapant simplement :"
        MSG_OR="ou"
        ;;
    es*)
        MSG_INSTALLING="[CMDHELPER] Instalando..."
        MSG_EXEC_CREATED="✓ Ejecutable creado en:"
        MSG_PATH_ADDED="✓ PATH añadido a"
        MSG_ALIAS_COMMENT="# Wrapper shell para CMDHELPER (soporta 'cd' persistente)"
        MSG_ALIAS_ADDED="✓ Funciones shell 'cmdhelper' y 'ch' configuradas en"
        MSG_DONE="¡Instalación completada con éxito!"
        MSG_ACTIVATE="Para activar 'ch' y 'cd' persistente en la sesión actual, ejecuta:"
        MSG_LAUNCH="Después podrás iniciarlo escribiendo simplemente:"
        MSG_OR="o"
        ;;
    pt*)
        MSG_INSTALLING="[CMDHELPER] Instalando..."
        MSG_EXEC_CREATED="✓ Executável criado em:"
        MSG_PATH_ADDED="✓ PATH adicionado a"
        MSG_ALIAS_COMMENT="# Wrapper shell para CMDHELPER (suporta 'cd' persistente)"
        MSG_ALIAS_ADDED="✓ Funções shell 'cmdhelper' e 'ch' configuradas em"
        MSG_DONE="Instalação concluída com sucesso!"
        MSG_ACTIVATE="Para ativar 'ch' e 'cd' persistente na sessão atual, execute:"
        MSG_LAUNCH="Depois você poderá iniciá-lo digitando simplesmente:"
        MSG_OR="ou"
        ;;
    de*)
        MSG_INSTALLING="[CMDHELPER] Installation läuft..."
        MSG_EXEC_CREATED="✓ Ausführbare Datei erstellt unter:"
        MSG_PATH_ADDED="✓ PATH hinzugefügt zu"
        MSG_ALIAS_COMMENT="# Shell-Wrapper für CMDHELPER (unterstützt persistentes 'cd')"
        MSG_ALIAS_ADDED="✓ Shell-Funktionen 'cmdhelper' und 'ch' konfiguriert in"
        MSG_DONE="Installation erfolgreich abgeschlossen!"
        MSG_ACTIVATE="Um 'ch' und persistentes 'cd' in der aktuellen Sitzung zu aktivieren, führe aus:"
        MSG_LAUNCH="Danach kannst du es einfach starten mit:"
        MSG_OR="oder"
        ;;
    *)
        MSG_INSTALLING="[CMDHELPER] Installing..."
        MSG_EXEC_CREATED="✓ Executable created at:"
        MSG_PATH_ADDED="✓ PATH added to"
        MSG_ALIAS_COMMENT="# Shell wrapper for CMDHELPER (supports persistent 'cd')"
        MSG_ALIAS_ADDED="✓ Shell functions 'cmdhelper' and 'ch' configured in"
        MSG_DONE="Installation completed successfully!"
        MSG_ACTIVATE="To activate 'ch' and persistent 'cd' in the current terminal session, run:"
        MSG_LAUNCH="Then you can launch it simply by typing:"
        MSG_OR="or"
        ;;
esac

# Installation directory selection
if [ "$(id -u)" -eq 0 ]; then
    INSTALL_DIR="/usr/local/bin"
    LIB_DIR="/usr/local/lib/cmdhelper"
else
    INSTALL_DIR="$HOME/.local/bin"
    LIB_DIR="$HOME/.local/share/cmdhelper"
fi

echo -e "\033[1;34m===================================================\033[0m"
echo -e "\033[1;32m$MSG_INSTALLING\033[0m"
echo -e "\033[1;34m===================================================\033[0m"

# Create directories
mkdir -p "$INSTALL_DIR"
mkdir -p "$LIB_DIR"

# Cleanly copy python application module and entrypoint (safe on Classic <-> Advanced switch)
rm -rf "$LIB_DIR/cmdhelper_app"
cp -r "$PROJECT_DIR/cmdhelper_app" "$LIB_DIR/"
cp "$PROJECT_DIR/cmdhelper" "$LIB_DIR/cmdhelper"
chmod +x "$LIB_DIR/cmdhelper"

# Create wrapper binary in INSTALL_DIR
WRAPPER_FILE="$INSTALL_DIR/cmdhelper"

cat << EOF > "$WRAPPER_FILE"
#!/usr/bin/env bash
export PYTHONPATH="$LIB_DIR:\$PYTHONPATH"
exec python3 "$LIB_DIR/cmdhelper" "\$@"
EOF

chmod +x "$WRAPPER_FILE"

echo -e "\033[1;32m$MSG_EXEC_CREATED $WRAPPER_FILE\033[0m"

# Function to add PATH and shell wrapper functions (cmdhelper + ch) to a given rc file
setup_user_rc() {
    local rc_file="$1"
    if [ -f "$rc_file" ]; then
        # Add PATH if missing
        if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]] && ! grep -q "$INSTALL_DIR" "$rc_file"; then
            echo "" >> "$rc_file"
            echo "export PATH=\"$INSTALL_DIR:\$PATH\"" >> "$rc_file"
            echo -e "\033[1;32m$MSG_PATH_ADDED $rc_file ($INSTALL_DIR)\033[0m"
        fi

        # Remove any previous managed CMDHELPER block or legacy 'alias ch' line
        # Write back with cat to preserve original owner and file permissions (even under sudo)
        local tmp_rc
        tmp_rc="$(mktemp)"
        awk '
            /^# >>> CMDHELPER >>>$/ { in_block=1; next }
            /^# <<< CMDHELPER <<<$/ { in_block=0; next }
            in_block { next }
            /^# Alias (per|for) CMDHELPER$/ { next }
            /^alias ch='\''cmdhelper'\''$/ { next }
            { print }
        ' "$rc_file" > "$tmp_rc"
        cat "$tmp_rc" > "$rc_file"
        rm -f "$tmp_rc"

        cat << EOF >> "$rc_file"
# >>> CMDHELPER >>>
$MSG_ALIAS_COMMENT
unalias ch 2>/dev/null || true
cmdhelper() {
    local last_dir_file target_dir rc
    last_dir_file="\$(mktemp /tmp/cmdhelper_cwd.XXXXXX 2>/dev/null || printf '/tmp/cmdhelper_cwd.%s' "\$\$")"
    CMDHELPER_LAST_DIR_FILE="\$last_dir_file" command cmdhelper "\$@"
    rc=\$?
    if [ -s "\$last_dir_file" ]; then
        target_dir="\$(cat "\$last_dir_file")"
        if [ -n "\$target_dir" ] && [ -d "\$target_dir" ]; then
            cd -- "\$target_dir" || true
        fi
    fi
    rm -f "\$last_dir_file"
    return \$rc
}
ch() {
    cmdhelper "\$@"
}
# <<< CMDHELPER <<<
EOF
        echo -e "\033[1;32m$MSG_ALIAS_ADDED $rc_file\033[0m"
    fi
}

# Setup PATH and Alias for current user
setup_user_rc "$HOME/.bashrc"
setup_user_rc "$HOME/.zshrc"

# If invoked with sudo, also setup for real user
if [ -n "$SUDO_USER" ] && [ "$SUDO_USER" != "root" ]; then
    REAL_HOME=$(eval echo "~$SUDO_USER")
    setup_user_rc "$REAL_HOME/.bashrc"
    setup_user_rc "$REAL_HOME/.zshrc"
fi

echo -e "\033[1;34m===================================================\033[0m"
echo -e "\033[1;32m$MSG_DONE\033[0m"
echo -e "$MSG_ACTIVATE"
echo -e "  \033[1;33msource ~/.bashrc\033[0m"
echo -e ""
echo -e "$MSG_LAUNCH"
echo -e "  \033[1;33mcmdhelper\033[0m   $MSG_OR   \033[1;33mch\033[0m"
echo -e "\033[1;34m===================================================\033[0m"
