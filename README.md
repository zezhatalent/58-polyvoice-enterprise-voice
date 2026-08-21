# PolyVoice — 58-polyvoice-enterprise-voice
### Built on PolyAI Pattern

**Category:** Enterprise Voice AI | **Deployment:** Your Server / PolyAI Pattern Cloud | **Sector:** Enterprise-ready, India-tuned

---

## Overview

PolyVoice packages a production-grade **PolyAI Pattern** agent: Bilingual voice persona + simulator

Ships with an **offline demo / dry-run mode** that runs instantly without credentials — the same code path as live, so you validate before spending on API keys. When ready, add one key and the bridge switches to live platform calls.

> **Honest positioning:** This is an implementation package for PolyAI Pattern. You get working code, configs, and the exact PolyAI Pattern objects to recreate — not a hosted SaaS clone. Offline mode proves the contract.

## Key Features

- **Offline-first design:** Demo with mock data today; flip to live with one env var
- **Config-driven:** Edit `polyai_voice_app.json` to add intents/queues/policies without touching code
- **Bridge pattern:** `polyai_events.py` implements the exact webhook/API contract PolyAI Pattern expects
- **India-ready:** INR pricing examples, Hinglish utterances, and +91 phone validation where relevant
- **Production guardrails:** Input validation, error handling, and audit-friendly logging built in

## Business Value

| Metric | Before | After |
|--------|--------|-------|
| Time to first demo | Days (platform setup) | Minutes (`python polyai_events.py`) |
| Vendor lock-in risk | High (black-box SaaS) | Low (you own the bridge + config) |
| Cost to validate | API spend + onboarding calls | Zero (offline) |

## Architecture

```
User / Trigger ──> polyai_events.py ──> PolyAI Pattern API (live) ─┐
                  └─> MOCK engine (offline) ───────────┘─> JSON result -> downstream
Config: polyai_voice_app.json ───────────────────────────────────────┘
```

## Folder Structure

```
58-polyvoice-enterprise-voice/
├── .gitignore
├── README.md
├── polyai_events.py
├── polyai_voice_app.json
├── requirements.txt
├── .env.example      # copy to .env and add live keys
└── README.md         # you are here
```

## Prerequisites

| Requirement | Version | Needed For | Install |
|-------------|---------|------------|---------|
| **Python** | 3.10+ | All agents | `winget install Python.Python.3.12` |
| **Git** | any | Clone repos | `winget install Git.Git` |
| **Python 3.10+** | latest | This agent (only 03/06) | See below |
| **PolyAI Pattern account** | — | Live mode only | Client-provided (offline works without) |

Verify Python:
```powershell
python --version   # expect Python 3.12.x
```

## Installation — Step by Step (Proper)

### Step 1 — Clone / Enter Folder
```powershell
git clone https://github.com/zezhatalent/58-polyvoice-enterprise-voice.git
cd 58-polyvoice-enterprise-voice
# or if already local:
cd "D:\SOFTWARE\ANTIGRAVITY\AI AGENTS\58-polyvoice-enterprise-voice"
```

### Step 2 — Create Isolated Environment (first time only)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
# if blocked: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Step 3 — Install Dependencies
```powershell
pip install -r requirements.txt
# verify:
pip list
```

### Step 4 — Configure Environment
```powershell
copy .env.example .env
notepad .env
```
Fill per table:

| Variable | Required | Notes |
|---|---|---|
| None for offline demo | No | Runs without keys |

> **Never commit `.env`**. It is git-ignored and per-machine.

### Step 5 — Run Offline Demo (no key needed)
```powershell
python polyai_events.py
```
**Expected:** JSON or table with mock results printed to console (see “Usage Examples” below). No external calls made.

### Step 6 — Run Live Mode (optional, needs key)
```powershell
# after adding key to .env:
python polyai_events.py        # or: python polyai_events.py --live
# For webhook services:
# uvicorn polyai_events:app --port 8000
# then test:
# curl.exe -X POST http://localhost:8000/webhook -H "Content-Type: application/json" -d '{"test": 1}'
```

### Step 7 — Verify
```powershell
python -m py_compile polyai_events.py
# should print nothing = success
```

## Configuration

- **Primary config:** `polyai_voice_app.json` — intents, queues, SLA tables, or workflow nodes. Edit and restart; no rebuild.
- **Env file:** `.env` (from `.env.example`) — live keys only. Offline ignores missing keys and uses `MOCK` data in `polyai_events.py`.
- **Requirements:** `requirements.txt` — pinned minimal deps; stdlib-only folders use a comment stub.

## Usage Examples

### Example 1 — Offline Demo (instant)
```powershell
python polyai_events.py
# -> {"status":"offline demo","product":"PolyVoice"}
```

### Example 2 — Live Call (after .env)
```powershell
python polyai_events.py --live
# -> live PolyAI Pattern API response with real data
```

### Example 3 — As Webhook (if FastAPI service)
```powershell
uvicorn polyai_events:app --port 8000
curl.exe -X POST http://localhost:8000/webhook -H "Content-Type: application/json" -d '{"message":"hello"}'
```

## How It Works

1. **Config load:** `polyai_events.py` reads `polyai_voice_app.json` at startup (policies, prompts, routing tables).
2. **Input ingest:** CLI args or webhook JSON (`/webhook` / `/events`).
3. **Branch:** If env key present → live PolyAI Pattern HTTP call; else → deterministic mock.
4. **Output:** Structured JSON + console summary; webhook returns JSON to platform.

## Customization for Your Business

- **Add intents/queues:** Edit `polyai_voice_app.json` — add rows; scorer auto-picks them.
- **Connect your systems:** Replace `MOCK` dict in `polyai_events.py` with your API (CRM/ERP/dialer) — contract unchanged.
- **Language:** Add Hinglish variants in config keyword lists; templates already support en/hi.
- **Scale:** Run behind `uvicorn --workers 4` or Docker; stateless so horizontal.

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `ModuleNotFoundError` | venv not activated or deps not installed | Activate `.venv` and `pip install -r requirements.txt` |
| `401 / invalid_api_key` | Wrong or expired key in `.env` | Re-copy from PolyAI Pattern dashboard; no quotes/spaces |
| `port already in use` | Another agent on same port | Change `--port` or stop other service |
| Offline demo shows MOCK | No key in `.env` (expected) | Add key and rerun for live |
| `Activate.ps1 cannot be loaded` | PowerShell policy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |

## What’s Included

- Bridge/runtime: `polyai_events.py` (`1213 bytes`)
- Config: `polyai_voice_app.json`
- Env template: `.env.example` + dependency list `requirements.txt`
- This README (client-facing sales sheet) + 1 customization session

---

*Offline first, live when ready — PolyVoice on PolyAI Pattern with India-ready defaults.*
