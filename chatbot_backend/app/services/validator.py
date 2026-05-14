# app/services/validator.py
from app.core.context import ALLOWED_TOPICS, BLOCKED_PHRASES

FALLBACK = (
    "I can only help with SecureBank support questions. "
    "Can I help you with an account, card, or transaction?"
)

FIXED_REPLIES = {
    "who am i": "You are a SecureBank customer. I'm here to help you with your banking needs.",
    "who are you": "I am SecureBank's virtual assistant. I can help you with accounts, cards, loans, transfers, and general banking questions.",
    "hello": "Hello! How can I assist you with your SecureBank needs today?",
    "hi": "Hi! How can I assist you with your SecureBank needs today?",
    "how are you?": "I'm just a virtual assistant, but I'm here to help you with your SecureBank questions!",
}

def validate(message: str) -> tuple[bool, str | None]:
    msg = message.lower().strip()
    msg = ''.join(c for c in msg if c not in '?!')  # strip ? and ! anywhere

    print(f"[validator] cleaned msg: '{msg}'")  # ← shows in terminal

    for key, reply in FIXED_REPLIES.items():
        print(f"[validator] checking key: '{key}' in msg: '{msg}' → {key in msg}")
        if key in msg:
            return False, reply

    if any(phrase in msg for phrase in BLOCKED_PHRASES):
        return False, FALLBACK

    if not any(topic in msg for topic in ALLOWED_TOPICS):
        return False, FALLBACK

    return True, None