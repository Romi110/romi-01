# Ollama Automation Scripting
*Calling a local LLM from Python, scheduling it with launchd or cron, and wiring it into Shortcuts and notifications*

---

## What Is It

Once Ollama is running locally (setup in [macos-ai-workstation.md](../infrastructure/macos-ai-workstation.md) or [linux-ai-workstation.md](../infrastructure/linux-ai-workstation.md)), every script on the machine can call a model over `http://localhost:11434` — no API key, no per-token cost, no data leaving the house. This file is the automation layer: the one Python function everything builds on, and how to run it unattended.

The examples are macOS-first (`launchd`, Shortcuts, `osascript` notifications). On Linux the same Python works unchanged; schedule it with `cron` or a systemd timer instead of `launchd`.

## Why It Matters

A chat window is the least valuable way to use a local model. The leverage is in jobs that run without you: summarizing yesterday's commits, triaging a downloads folder, drafting notes from files. That is where a free, private model beats a paid API.

## Core Concepts

### Automation on macOS

#### Python + Ollama API — The Foundation

One function covers everything:

```python
import requests

def ask(prompt, model="llama3.1:8b", system=None):
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    
    r = requests.post("http://localhost:11434/api/chat",
        json={"model": model, "messages": messages, "stream": False})
    return r.json()["message"]["content"]

# Examples
summary = ask(f"Summarize this git diff in plain English:\n{diff_text}")
script = ask("Write a Python script that monitors disk usage and sends a desktop notification when any volume is above 90%")
review = ask(f"Review this bash script for bugs:\n{script_text}", 
             system="You are a senior DevOps engineer. Be direct. List problems only.")
```

#### launchd — macOS's cron Replacement

macOS uses launchd instead of cron for scheduled tasks. You write a `.plist` file and load it with `launchctl`. It's more verbose than cron but more reliable — it handles machine sleep/wake and missed jobs better.

**Example: run a Python script every morning at 7am**

Create `~/Library/LaunchAgents/com.romi.morning-summary.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" 
    "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.romi.morning-summary</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/Users/romi/scripts/morning-summary.py</string>
    </array>
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key>
        <integer>7</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
    <key>StandardOutPath</key>
    <string>/tmp/morning-summary.log</string>
    <key>StandardErrorPath</key>
    <string>/tmp/morning-summary-error.log</string>
</dict>
</plist>
```

Load it:
```bash
launchctl load ~/Library/LaunchAgents/com.romi.morning-summary.plist
launchctl list | grep romi   # verify it's loaded
```

Cron still works on macOS if you prefer the syntax — `crontab -e` — but launchd handles sleep/wake more reliably. For anything time-sensitive, use launchd.

#### macOS Shortcuts + Ollama

Apple Shortcuts can call shell scripts, which can call Ollama. This lets you trigger LLM tasks from a keyboard shortcut, menu bar, or Siri.

In Shortcuts: New Shortcut → Add Action → "Run Shell Script" → set to `/bin/zsh` → write:

```bash
input=$(pbpaste)  # grab clipboard content
result=$(curl -s http://localhost:11434/api/generate \
    -d "{\"model\":\"llama3.1:8b\",\"prompt\":\"Summarize this in 3 bullets:\\n$input\",\"stream\":false}" \
    | python3 -c "import sys,json; print(json.load(sys.stdin)['response'])")
echo "$result" | pbcopy  # put result on clipboard
osascript -e "display notification \"Summary copied to clipboard\" with title \"Ollama\""
```

Assign a keyboard shortcut to it. Now: select text anywhere, hit your shortcut, get a summary on your clipboard. No cloud, no API call, no subscription.

#### macOS Notification from Scripts

```python
import subprocess

def notify(title, message):
    subprocess.run([
        "osascript", "-e",
        f'display notification "{message}" with title "{title}"'
    ])

notify("Script complete", "Processed 47 files")
```

## Connections

- [../infrastructure/macos-ai-workstation.md](../infrastructure/macos-ai-workstation.md) — hardware and software setup on Apple Silicon
- [../infrastructure/linux-ai-workstation.md](../infrastructure/linux-ai-workstation.md) — the Linux/NVIDIA path; same API, cron instead of launchd
- [building-with-claude-api.md](building-with-claude-api.md) — the hosted-API equivalent, for tasks that need a frontier model
- [ai-productivity-stack.md](ai-productivity-stack.md) — where scripted local models fit among other AI tools

## Status
- [x] Initial file written
- [ ] Could explain this to someone else
- [ ] Actively practicing or applying
- [x] Connected to other knowledge files

*Split from macos-ai-workstation.md — 2026-12-22*
