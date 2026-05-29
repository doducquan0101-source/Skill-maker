# Setup — Claude Collider (SuperCollider) on Windows

This is the one-time local setup that powers the `/cook` skill. It wires
Claude Code to a live **SuperCollider** audio engine through the
**[Claude Collider](https://github.com/jeremyruppel/claude-collider)** MCP server,
so Claude can play, sequence, and record sound in real time on your machine.

> **Read this first — the one hard limitation.** Claude **cannot hear** what it
> makes. It sends commands to the engine "blind." *You* are the ears: it plays,
> you listen, you redirect ("more swing", "darker pad"). That loop is the whole
> point of running this locally instead of in the cloud.

> **Windows is unproven for this tool.** Claude Collider's own docs target
> macOS/Linux. SuperCollider and Node both run fine on Windows, so it *should*
> work — but **Phase 0 below is a verification gate**. If it won't boot on
> Windows, jump to [Fallback: Strudel](#fallback-strudel-browser-based) and the
> `/cook` skill works unchanged.

---

## Prerequisites

| Requirement | Notes |
|---|---|
| **SuperCollider** | Install the latest from <https://supercollider.github.io/downloads>. Default path: `C:\Program Files\SuperCollider-3.x.x\`. |
| **Node.js 18+** | <https://nodejs.org> (LTS). Verify with `node --version`. |
| **Git** | <https://git-scm.com/download/win>. |
| **Claude Code CLI** | This environment. |
| **An audio output** | Headphones/speakers. SuperCollider uses the default Windows audio device. |

---

## Step 1 — Install Claude Collider

Open **PowerShell** and pick a folder to clone into (example uses `C:\tools`):

```powershell
cd C:\tools
git clone https://github.com/jeremyruppel/claude-collider.git
cd claude-collider
npm install
npm run build
npm test
```

`npm run build` produces `C:\tools\claude-collider\dist\index.js` — note that
path, you need it in Step 3.

---

## Step 2 — Install the ClaudeCollider quark into SuperCollider

SuperCollider loads extensions from its **Extensions** folder. On Windows that is:

```
%LOCALAPPDATA%\SuperCollider\Extensions
```

(usually `C:\Users\<YOU>\AppData\Local\SuperCollider\Extensions`)

Create that folder if it doesn't exist, then **copy** the `ClaudeCollider`
subfolder from the cloned repo into it:

```powershell
$ext = "$env:LOCALAPPDATA\SuperCollider\Extensions"
New-Item -ItemType Directory -Force -Path $ext | Out-Null
Copy-Item -Recurse -Force "C:\tools\claude-collider\ClaudeCollider" "$ext\ClaudeCollider"
```

> Prefer a symlink (so `git pull` updates it automatically)? Run PowerShell as
> Administrator and use:
> `New-Item -ItemType SymbolicLink -Path "$ext\ClaudeCollider" -Target "C:\tools\claude-collider\ClaudeCollider"`

---

## Step 3 — Register the MCP server with Claude Code

Use **project scope** so it only loads for this repo. Replace the path if you
cloned elsewhere. Pick folders for your samples and recordings (they can be empty
for now):

```powershell
claude mcp add -t stdio -s project ^
  -e CC_SAMPLES_PATH=C:\music\samples ^
  -e CC_RECORDINGS_PATH=C:\music\recordings ^
  claude-collider -- node C:\tools\claude-collider\dist\index.js
```

If SuperCollider's `sclang.exe` isn't auto-detected, add its path:

```powershell
  -e SCLANG_PATH="C:\Program Files\SuperCollider-3.13.0\sclang.exe" ^
```

Other useful env vars (optional): `SC_BOOT_TIMEOUT` (default `10000` ms — bump to
`20000` on slower machines), `DEBUG=claude-collider` (logs to
`/tmp/claude-collider.log`, or `%TEMP%\claude-collider.log` on Windows).

Restart Claude Code after adding the server.

---

## Step 4 — VERIFICATION GATE (do not skip)

This is the Phase 0 decision point. In a Claude Code session **in this repo**,
confirm the MCP server is connected, then ask Claude to run a smoke test:

1. **Connected?** Run `/mcp` (or `claude mcp list`) — `claude-collider` should
   show as connected, exposing tools like `cc_execute`, `cc_status`,
   `cc_control`, `cc_recording`.
2. **Boots + makes sound?** Ask Claude: *"Use cc_status to list available synths,
   then cc_execute to play a single kick drum, then stop."* You should **hear** a
   kick. (First `cc_execute` auto-boots the audio server — allow a few seconds.)
3. **Records?** Ask Claude: *"Start a recording with cc_recording, play 2 bars of
   a four-on-the-floor kick, stop, and stop the recording."* Confirm a `.wav`
   landed in your `CC_RECORDINGS_PATH`.

**If all three pass →** you're done. Run `/cook` to start making beats.

**If it fails on Windows** (server won't connect, sclang won't boot, or no
audio) → don't fight it. Use the fallback below; `/cook` is written to work
with either engine.

---

## Fallback: Strudel (browser-based)

Strudel is a free, cross-platform live-coding environment that runs entirely in
the browser — guaranteed to work on Windows. It's pattern-centric (great for
rage/trap and experimental rhythms) rather than deep synthesis, but the
`/cook` creative workflow is identical; only the engine adapter changes.

- **Manual / instant:** open <https://strudel.cc>, and `/cook` will generate
  Strudel pattern code for you to paste and hear immediately.
- **MCP (driven by Claude):** install one of the maintained Strudel MCP servers
  for hands-off control:
  - `williamzujkowski/live-coding-music-mcp` (27 tools, real audio out)
  - `phildougherty/strudel-mcp-bridge` (browser extension + MCP)

  Register it the same way as Step 3 (`claude mcp add ...`) per that repo's
  README, then re-run the Step 4 verification (play a kick, confirm sound).

When `/cook` runs, tell it which engine you verified ("Claude Collider" or
"Strudel") and it adapts.

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| `claude-collider` not listed in `/mcp` | Re-check the `dist/index.js` path in Step 3; confirm `npm run build` succeeded; restart Claude Code. |
| Server connects but no sound | Confirm Windows default audio device; check the SC server actually booted (`cc_status`); raise `SC_BOOT_TIMEOUT`. |
| `sclang not found` | Set `SCLANG_PATH` to your exact `sclang.exe` (Step 3). |
| Boot times out | Raise `SC_BOOT_TIMEOUT=20000`; close other audio apps holding the device. |
| Quark errors in SC | Confirm the `ClaudeCollider` folder is directly inside `...\SuperCollider\Extensions\` (not nested an extra level). |
| Still stuck on Windows | Switch to the Strudel fallback above. |
