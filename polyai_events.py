import json

with open("polyai_voice_app.json", encoding="utf-8") as f:
    APP = json.load(f)

MOCK = {
    "get_last_bill": {"amount_inr": 1450, "paid_on": "3 Aug"},
    "check_outage_status": {"eta": "today 6 PM"},
}


def detect_lang(text: str) -> str:
    return "hi-IN" if any("\u0900" <= ch <= "\u097f" for ch in text) else "en-IN"


def match_intent(text: str) -> dict | None:
    t = text.lower()
    for node in APP["dialog"][1:]:
        if any(k in t for k in node.get("match", [])):
            return node
    return None


def simulate(utterance: str) -> None:
    lang = detect_lang(utterance)
    print(f"USER ({lang}): {utterance}")
    node = match_intent(utterance)
    if not node:
        reply_key = APP["persona"]["fallback"]
        print(f"MEERA   : {reply_key}\n")
        return
    data = MOCK.get(node["action"], {})
    reply = node["say"][("hi" if lang == "hi-IN" else "en")]
    for k, v in data.items():
        reply = reply.replace("{{%s}}" % k, str(v))
    print(f"MEERA   : {reply}\n")


if __name__ == "__main__":
    for u in ["Hi, I want to check my bill", "mera bill kab aaya?", "there is no electricity since morning", "I want to talk to an agent"]:
        simulate(u)
