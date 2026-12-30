# CMDHELPER - Assistente Interativo de Comandos Shell para Console e SSH (MX-Linux / Debian)

[🇮🇹 Italiano](README.md) | [🇬🇧 English](README.en.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | 🇵🇹 **Português** | [🇩🇪 Deutsch](README.de.md)

**CMDHELPER** é uma aplicação de terminal TUI (Terminal User Interface) leve e muito rápida projetada para MX-Linux e qualquer sistema Linux baseado em Debian, ideal para consoles locais e sessões **SSH**.

Ela permite armazenar, organizar, navegar, pesquisar, parametrizar e executar comandos shell rapidamente sem precisar decorar sintaxes complexas ou percorrer infinitamente o histórico do terminal.

---

## 🌟 Principais Recursos

- 🚀 **Zero dependências externas**: Desenvolvido em Python 3 puro (`curses`, `json`, `subprocess`). Funciona imediatamente em qualquer servidor Linux/SSH sem bibliotecas de terceiros nem ambientes virtuais.
- 🌍 **Multilíngue (6 idiomas: IT, EN, FR, ES, PT, DE)**: Detecta automaticamente o idioma do sistema (`LANG` / `LC_ALL`), permite escolher o idioma na TUI com **`l`** (via janela de seleção salva em `commands.json`), ou forçá-lo via CLI com `--lang it|en|fr|es|pt|de`.
- 🔍 **Pesquisa instantânea**: Pressione `/` ou `s` para filtrar comandos por título, sintaxe, descrição, categoria ou tags.
- 📋 **Preenchimento guiado de parâmetros e valores padrão**: Reconhece marcadores `{parametro}`, permite configurar valores padrão e descrições opcionais diretamente pela TUI (`a` / `m`) e exibe um diálogo antes da execução.
- ↕️ **Reordenação interativa, clonagem e gestão de categorias**: Reordene comandos dentro de qualquer grupo — e também as próprias categorias — com **`ESPAÇO`** + setas cima/baixo. Clone um comando rapidamente com **`y`** para editá-lo em seguida com `m`. Crie, renomeie e exclua categorias no painel Categorias.
- ✏️ **Edição rápida na hora**: Pressione `e` para ajustar livremente a linha de comando final antes de executar.
- 📂 **Suporte a `cd` persistente**: Executar comandos `cd` dentro do CMDHELPER atualiza o diretório atual para os comandos seguintes *e* altera automaticamente o diretório do seu shell pai ao sair (via funções wrapper configuradas pelo `install.sh`).
- 💾 **Banco de dados JSON portável**: Armazenado em `~/.config/cmdhelper/commands.json` (respeita `XDG_CONFIG_HOME`) com escrita atômica. Fácil de fazer backup ou compartilhar entre servidores.
- 🌐 **Pré-populado com 37 comandos úteis**:
  - **Custom** (exibida por padrão ao iniciar, seguida de **Todos os comandos**)
  - Rede & SSH (`ss`, `ip`, `scp`, `rsync`, `ping`, `ssh-copy-id`, `curl`)
  - Arquivos & Compactação (`tar.gz`, `find`, `grep`, `ln -s`)
  - Sistema & Processos (`ps`, `systemctl`, `journalctl`, `pkill`)
  - Discos & Armazenamento (`df`, `lsblk`, `du`, `mount`)
  - Usuários & Permissões (`chmod -R`, `chown -R`, `usermod`)
  - Pacotes APT (`apt update/upgrade`, `apt search/install`, `autoremove`)
  - Git (`status`, `log --graph`, `commit`, `reset --soft`)
  - MX-Linux & Hardware (`inxi`, `lspci`, `uname`)

---

## 📦 Instalação Rápida

Execute o script de instalação incluído:

```bash
./install.sh
```

O script instala `cmdhelper` em `~/.local/bin` (ou `/usr/local/bin` se executado como `root`) e configura as funções wrapper `cmdhelper` e **`ch`** em `~/.bashrc` e `~/.zshrc` (habilitando a mudança de diretório persistente com `cd`).

Recarregue o perfil do shell na sessão atual:

```bash
source ~/.bashrc
```

---

## ⌨️ Como Usar

### 1. Interface Gráfica de Terminal (TUI)

Para iniciar a interface interativa:

```bash
cmdhelper
# ou com o comando curto
ch
# forçar um idioma para esta sessão (it, en, fr, es, pt, de)
ch --lang pt
ch --lang en
```

#### Atalhos de teclado na TUI

| Tecla | Ação |
| :--- | :--- |
| **`CIMA` / `BAIXO`** ou **`k` / `j`** | Percorrer a lista de comandos ou categorias |
| **`TAB`** / **`ESQUERDA` / `DIREITA`** | Alternar entre o painel Categorias e a lista de Comandos |
| **`/`** ou **`s`** | Ativar a pesquisa em tempo real |
| **`ENTER`** | Abrir o diálogo de parâmetros (se houver) e executar o comando |
| **`e`** | Edição rápida do comando antes de executar |
| **`a`** | Adicionar novo comando (ou criar categoria no painel Categorias) |
| **`m`** | Editar o comando selecionado (ou renomear a categoria no painel Categorias) |
| **`y`** | Clonar o comando selecionado logo abaixo (mantendo tags e valores padrão, pronto para editar com `m`) |
| **`d`** ou **`DELETE`** | Excluir o comando selecionado (ou excluir a categoria escolhendo entre mover seus comandos para `Custom` ou apagar tudo) |
| **`ESPAÇO`** | Reordenar o comando ou a categoria selecionada (`CIMA`/`BAIXO` para mover, `ESPAÇO` para fixar, `ESC` para cancelar) |
| **`l`** | Abrir a janela de seleção de idioma (`IT`, `EN`, `FR`, `ES`, `PT`, `DE`) |
| **`c`** | Abrir `~/.config/cmdhelper/commands.json` no `nano` |
| **`?`** ou **`h`** | Mostrar a tela de ajuda e atalhos |
| **`q`** ou **`ESC`** | Sair do CMDHELPER (ou cancelar busca/reordenação/diálogo) |

---

### 2. Modo Linha de Comando (CLI Direct)

Você também pode interagir com o CMDHELPER sem abrir a TUI:

- **Pesquisar comandos salvos:**
  ```bash
  ch search ping
  ```

- **Listar todos os comandos salvos por categoria:**
  ```bash
  ch list
  ```

- **Adicionar um novo comando personalizado:**
  ```bash
  ch add -t "Criar arquivo zip" -c "zip -r {arquivo}.zip {pasta}" -cat "Arquivos" -d "Compacta uma pasta em formato zip"
  ```

- **Exibir versão ou forçar idioma em qualquer subcomando CLI:**
  ```bash
  ch --version
  ch --lang pt list
  ch --lang en search ping
  ```

---

## 💡 Comandos Personalizados com Parâmetros e Valores Padrão

Use a sintaxe `{nome_parametro}` ao adicionar ou editar um comando (via `a`/`m` na TUI, `ch add`, ou em `~/.config/cmdhelper/commands.json`).

Exemplo:
```bash
rsync -avz --progress -e 'ssh -p {porta}' {origem} {usuario}@{host_remoto}:{destino}
```

- Ao salvar um comando com parâmetros na TUI (`a` ou `m`), o CMDHELPER abre automaticamente a janela **Parâmetros** para configurar um **valor padrão** (`ENTER`) e uma **descrição** opcional (`D`), com prévia ao vivo antes de salvar (`S`).
- Ao executar o comando (`ENTER`), o CMDHELPER já pré-preenche esses valores padrão.

---

## 🔧 Arquivo de Configuração

Todos os dados (comandos, valores padrão, categorias personalizadas, ordem das categorias e idioma preferido) são salvos em formato JSON legível em:
`~/.config/cmdhelper/commands.json`

Você pode fazer backup ou copiar `commands.json` entre diferentes servidores Linux e sessões SSH.

