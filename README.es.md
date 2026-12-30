# CMDHELPER - Asistente Interactivo de Comandos Shell para Consola y SSH (MX-Linux / Debian)

[🇮🇹 Italiano](README.md) | [🇬🇧 English](README.en.md) | [🇫🇷 Français](README.fr.md) | 🇪🇸 **Español** | [🇵🇹 Português](README.pt.md) | [🇩🇪 Deutsch](README.de.md)

**CMDHELPER** es una aplicación de terminal TUI (Terminal User Interface) ligera y muy rápida diseñada para MX-Linux y cualquier sistema Linux basado en Debian, ideal para consolas locales y sesiones **SSH**.

Permite guardar, organizar, explorar, buscar, parametrizar y ejecutar comandos shell rápidamente sin tener que recordar toda la sintaxis ni recorrer infinitamente el historial del terminal.

---

## 🌟 Características Principales

- 🚀 **Cero dependencias externas**: Desarrollado en Python 3 puro (`curses`, `json`, `subprocess`). Funciona de inmediato en cualquier servidor Linux/SSH sin necesidad de librerías externas ni entornos virtuales.
- 🌍 **Multilingüe (6 idiomas: IT, EN, FR, ES, PT, DE)**: Detecta automáticamente el idioma del sistema (`LANG` / `LC_ALL`), permite elegir el idioma en la TUI con **`l`** (mediante un selector guardado en `commands.json`), o forzarlo desde la CLI con `--lang it|en|fr|es|pt|de`.
- 🔍 **Búsqueda instantánea**: Pulsa `/` o `s` para filtrar comandos por título, sintaxis, descripción, categoría o etiquetas.
- 📋 **Rellenado guiado de parámetros y valores por defecto**: Detecta automáticamente los marcadores `{parametro}`, permite configurar valores por defecto y descripciones opcionales desde la TUI (`a` / `m`) y muestra un diálogo para confirmarlos antes de ejecutar.
- ↕️ **Reordenación interactiva, clonación y gestión de categorías**: Reordena los comandos dentro de cada grupo —y también las propias categorías— con **`ESPACIO`** + flechas arriba/abajo. Clona un comando al instante con **`y`** para editarlo después con `m`. Crea, renombra y elimina categorías desde el panel Categorías.
- ✏️ **Edición rápida sobre la marcha**: Pulsa `e` para modificar libremente el comando final antes de ejecutarlo.
- 📂 **Soporte de `cd` persistente**: Ejecutar comandos `cd` dentro de CMDHELPER actualiza el directorio actual para los comandos siguientes *y* cambia automáticamente el directorio de tu shell padre al salir (mediante las funciones wrapper configuradas por `install.sh`).
- 💾 **Base de datos JSON portable**: Guardada en `~/.config/cmdhelper/commands.json` (respeta `XDG_CONFIG_HOME`) con escritura atómica. Fácil de respaldar o compartir entre servidores.
- 🌐 **Pre-poblado con 37 comandos útiles**:
  - **Custom** (mostrada por defecto al iniciar, seguida de **Todos los comandos**)
  - Red & SSH (`ss`, `ip`, `scp`, `rsync`, `ping`, `ssh-copy-id`, `curl`)
  - Archivos & Compresión (`tar.gz`, `find`, `grep`, `ln -s`)
  - Sistema & Procesos (`ps`, `systemctl`, `journalctl`, `pkill`)
  - Discos & Almacenamiento (`df`, `lsblk`, `du`, `mount`)
  - Usuarios & Permisos (`chmod -R`, `chown -R`, `usermod`)
  - Paquetes APT (`apt update/upgrade`, `apt search/install`, `autoremove`)
  - Git (`status`, `log --graph`, `commit`, `reset --soft`)
  - MX-Linux & Hardware (`inxi`, `lspci`, `uname`)

---

## 📦 Instalación Rápida

Ejecuta el script de instalación incluido:

```bash
./install.sh
```

El script instala `cmdhelper` en `~/.local/bin` (o `/usr/local/bin` si se ejecuta como `root`) y configura las funciones wrapper `cmdhelper` y **`ch`** en `~/.bashrc` y `~/.zshrc` (habilitando el cambio de directorio persistente con `cd`).

Recarga la configuración del shell en la sesión actual:

```bash
source ~/.bashrc
```

---

## ⌨️ Modo de Uso

### 1. Interfaz Gráfica de Terminal (TUI)

Para iniciar la interfaz interactiva:

```bash
cmdhelper
# o con el comando corto
ch
# forzar un idioma en esta sesión (it, en, fr, es, pt, de)
ch --lang es
ch --lang en
```

#### Atajos de teclado en la TUI

| Tecla | Acción |
| :--- | :--- |
| **`ARRIBA` / `ABAJO`** o **`k` / `j`** | Desplazarse por la lista de comandos o categorías |
| **`TAB`** / **`IZQUIERDA` / `DERECHA`** | Cambiar entre el panel Categorías y la lista de Comandos |
| **`/`** o **`s`** | Activar la búsqueda en tiempo real |
| **`ENTER`** | Abrir el diálogo de parámetros (si existen) y ejecutar el comando |
| **`e`** | Edición rápida del comando antes de ejecutarlo |
| **`a`** | Añadir un nuevo comando (o crear una categoría en el panel Categorías) |
| **`m`** | Editar el comando seleccionado (o renombrar la categoría en el panel Categorías) |
| **`y`** | Clonar el comando seleccionado justo debajo (conservando etiquetas y valores por defecto, listo para editar con `m`) |
| **`d`** o **`SUPR`** | Eliminar el comando seleccionado (o eliminar la categoría eligiendo entre mover sus comandos a `Custom` o borrarlo todo) |
| **`ESPACIO`** | Reordenar el comando o la categoría seleccionada (`ARRIBA`/`ABAJO` para mover, `ESPACIO` para fijar, `ESC` para cancelar) |
| **`l`** | Abrir el selector de idioma (`IT`, `EN`, `FR`, `ES`, `PT`, `DE`) |
| **`c`** | Abrir `~/.config/cmdhelper/commands.json` en `nano` |
| **`?`** o **`h`** | Mostrar la pantalla de ayuda y atajos |
| **`q`** o **`ESC`** | Salir de CMDHELPER (o cancelar búsqueda/reordenación/diálogo) |

---

### 2. Modo Línea de Comandos (CLI Direct)

También puedes interactuar con CMDHELPER sin abrir la TUI:

- **Buscar comandos guardados:**
  ```bash
  ch search ping
  ```

- **Listar todos los comandos guardados por categoría:**
  ```bash
  ch list
  ```

- **Añadir un nuevo comando personalizado:**
  ```bash
  ch add -t "Crear archivo zip" -c "zip -r {archivo}.zip {carpeta}" -cat "Archivos" -d "Comprime una carpeta en formato zip"
  ```

- **Mostrar la versión o forzar el idioma en cualquier subcomando CLI:**
  ```bash
  ch --version
  ch --lang es list
  ch --lang en search ping
  ```

---

## 💡 Comandos Personalizados con Parámetros y Valores por Defecto

Usa la sintaxis `{nombre_parametro}` al añadir o editar un comando (con `a`/`m` en la TUI, `ch add`, o en `~/.config/cmdhelper/commands.json`).

Ejemplo:
```bash
rsync -avz --progress -e 'ssh -p {puerto}' {origen} {usuario}@{host_remoto}:{destino}
```

- Al guardar un comando con parámetros en la TUI (`a` o `m`), CMDHELPER abre automáticamente el diálogo **Parámetros** para definir un **valor por defecto** (`ENTER`) y una **descripción** opcional (`D`) con vista previa en vivo antes de guardar (`S`).
- Al ejecutar el comando (`ENTER`), CMDHELPER rellena automáticamente esos valores por defecto.

---

## 🔧 Archivo de Configuración

Todos los datos (comandos, valores por defecto, categorías personalizadas, orden de categorías e idioma preferido) se guardan en formato JSON legible en:
`~/.config/cmdhelper/commands.json`

Puedes hacer copias de seguridad o compartir `commands.json` entre diferentes servidores Linux y sesiones SSH.

