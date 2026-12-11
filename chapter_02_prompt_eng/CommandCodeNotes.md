# Command Code — Install & Login Notes (Windows & macOS)

Quick reference for installing the **Command Code** CLI (https://commandcode.ai) and signing in from the terminal.
Command Code is a coding agent CLI that works with Claude, GPT, DeepSeek, GLM, Qwen, MiniMax and other models.

---

## 1. Prerequisites

Command Code is installed through npm, so you need **Node.js 22 or newer** (the current LTS). It refuses to start on Node 20 and below.

Verify both are installed:

```bash
node -v
npm -v
```

- `node -v` must print `v22.x` or newer. If it's older, upgrade Node first (see [Troubleshooting](#8-troubleshooting)).
- If the commands return "command not found" / "not recognized", install Node.js from https://nodejs.org (LTS) and restart your terminal.

---

## 2. ⚠️ The `cmd` vs `cmdc` alias (read this first)

| Where you run it | Alias |
|---|---|
| **macOS, Linux, WSL** | `cmd` |
| **Native Windows** (PowerShell, Windows Terminal, Git Bash) | `cmdc` |
| Anywhere | `command-code` (full name, always works) |

On native Windows, `cmd` is already the built-in Windows command shell, so Command Code **cannot** claim that name — it uses **`cmdc`** instead. Everywhere the docs write `cmd`, Windows users should read it as `cmdc` (`cmdc login`, `cmdc --version`, `cmdc -r`, `cmdc update`).

---

## 3. Install Command Code

The package is installed **globally** so the command is available everywhere.

### Windows (PowerShell / Windows Terminal / Git Bash)

```powershell
npm i -g command-code@latest
```

### macOS (Terminal / zsh)

```bash
npm i -g command-code@latest
```

> On macOS, if you get a permissions error (EACCES), either configure a user-owned npm prefix or run with `sudo` if your system npm uses a root-owned prefix:
>
> ```bash
> sudo npm i -g command-code@latest
> ```

### Verify the install

```bash
cmd --version    # macOS / Linux / WSL
cmdc --version   # native Windows
```

---

## 4. Log in

The CLI uses a browser-based login tied to your Command Code account.

```bash
cmd login     # macOS / Linux / WSL
cmdc login    # native Windows
```

What happens:

1. A browser window opens to the Command Code sign-in page.
2. Complete the login (create an account if you don't have one) and click **Authorize**.
3. The terminal shows `✔ Logged in as <yourname>` and the API key is stored in `~/.commandcode/auth.json`.

> If Chrome shows a **"Local Network Access"** prompt during login, click **Allow** — this is expected and safe. Command Code runs a temporary local server to receive the OAuth callback.

### Verify you are logged in

```bash
cmd status
```

`cmd status` shows your authentication status (and which credential source is active).

### Log out

```bash
cmd logout
```

### Headless / CI login (no browser)

For CI, Docker, or SSH with no browser, create an API key at https://commandcode.ai/studio and export it as an environment variable instead of running `cmd login`:

```bash
export COMMAND_CODE_API_KEY="your-api-key"
cmd -p "Run my workflow"
```

The env var takes precedence over `~/.commandcode/auth.json`. Treat the key as a secret — never commit it to a repo.

---

## 5. Start using it

```bash
cmd                        # start an interactive session
cmd "fix the login bug"    # start with an initial task
cmd -c                     # continue the most recent session
cmd -r                     # resume a past session from history
cmd -p "your query"        # non-interactive / headless run
cmd --trust                # skip the project trust prompt
cmd --list-models          # list available models
cmd -m claude-sonnet-4-6   # run on a specific model
cmd update                 # update to the latest version
```

The first time you run `cmd` in a project, it asks whether to trust the files in that folder — select **Yes, proceed** (or use `cmd --trust`). It asks once per project directory.

Inside a session, use `/help` for commands, `/model` to switch models, and `/exit` or `/quit` to leave.

---

## 6. Windows-specific notes

- **WSL is recommended.** Run `wsl --install` from an Administrator PowerShell, restart, then install Command Code *inside* the WSL shell — the alias there is plain `cmd` and everything works as documented.
- **Keep repositories on the Linux filesystem** (`~/code`, not `/mnt/c/...`) — crossing the `/mnt/c` boundary is slow.
- **Native Windows** is fully supported too (PowerShell, Windows Terminal, Git Bash) — just use `cmdc`.

---

## 7. macOS-specific notes

- If the global install fails with EACCES, use `sudo npm i -g command-code@latest` or configure a user-owned npm prefix.
- If `cmd` is not found after install, the global bin directory (`<npm prefix>/bin`) is not on your `PATH`. Add it to your shell profile:

```bash
echo 'export PATH="$(npm config get prefix)/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

---

## 8. Troubleshooting

| Problem | Fix |
|---|---|
| "Command Code needs Node.js 22 or newer" | Upgrade Node (`n lts`, `nvm install --lts`, `brew upgrade node`, `winget install OpenJS.NodeJS.LTS`), then reinstall: `npm i -g command-code` |
| `cmd` / `cmdc` not recognized after install | Run `npm config get prefix`, add `<prefix>/bin` to `PATH`, restart the terminal |
| Login fails / session expired | Run `cmd logout` then `cmd login` again |
| Still failing after re-login | Delete `~/.commandcode/auth.json` and retry `cmd login` |
| Chrome prompt "Local Network Access" | Click **Allow** — expected during OAuth callback |
| Update to latest version | `cmd update` (or `cmdc update` on native Windows) |

---

## Quick cheat-sheet

| Task | Windows (native) | macOS |
|---|---|---|
| Install | `npm i -g command-code@latest` | `npm i -g command-code@latest` |
| Alias | `cmdc` | `cmd` |
| Verify | `cmdc --version` | `cmd --version` |
| Log in | `cmdc login` | `cmd login` |
| Check status | `cmdc status` | `cmd status` |
| Log out | `cmdc logout` | `cmd logout` |
| Start session | `cmdc` | `cmd` |
| Headless run | `cmdc -p "query"` | `cmd -p "query"` |
| Update | `cmdc update` | `cmd update` |
| Exit session | `/exit` or `/quit` | `/exit` or `/quit` |
