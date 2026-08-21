# PolyVoice — Enterprise Voice Assistant Design
### Built on PolyAI patterns (implementation package)

**Category:** Enterprise Voice AI | **Deployment:** PolyAI platform (design package) | **Sector:** Utilities, telecom, banking hotlines

---

## Overview

PolyVoice packages an enterprise voice assistant in the **PolyAI mold**: a
bilingual dialog design (English + Hindi), persona definition ("Meera"),
intent matching with code-mixed keywords, API-backed answers, and the
voice-quality settings that make callers tolerate automation at all
(barge-in, fast endpointing).

The included event simulator replays real caller utterances through the design.

## Key Features

- Automatic language detection per utterance (Devanagari detection built in)
- Intent nodes for bill status, outage status, human handoff
- Voice-quality tuning block: barge-in, 500ms endpointing, interruption grace
- Mock API responses wired to every action node

## Business Value

| Metric | Impact |
|--------|--------|
| Call containment | Bill/outage queries resolved by persona |
| CSAT | Human-like pacing, no robotic dead-ends |
| Hindi-first callers | Served natively, not translated |

## How It Works

```
Caller speech ──► language detect ──► intent match ──► API action ──> localized spoken answer
```

## Technical Requirements

- Python 3.10+ to run simulator. Stdlib.
- PolyAI enterprise account for live deployment

## Installation & Setup — Step by Step

```powershell
cd 58-polyvoice-enterprise-voice
python polyai_events.py
```

Expected: four simulated turns including a Hindi query answered in Hindi.

## Customization for Your Business

- Add intents: payment plan, meter reading submission, complaint registration
- Extend to regional languages (Tamil, Telugu) with new `say` blocks
- Point actions at your billing/OIS systems at delivery

## What's Included

- Dialog design (`polyai_voice_app.json`)
- Event simulator (`polyai_events.py`)
- Documentation and 1 customization session

---

*Voice automation callers actually stay on the line for.*
