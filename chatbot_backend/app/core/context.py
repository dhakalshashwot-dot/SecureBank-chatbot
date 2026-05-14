# app/core/context.py
# ══════════════════════════════════════════════════
#  EDIT THIS FILE to customise the bot's behaviour.
#  Nothing else needs changing when you switch domain.
# ══════════════════════════════════════════════════

# Words/phrases the validator accepts before sending to LLM
ALLOWED_TOPICS = [
    # Accounts
    "account", "accounts", "balance", "statement", "statements", "open", "close",
    "savings", "checking", "current", "fixed deposit", "fd",
    # Cards
    "card", "cards", "credit card", "debit card", "block", "freeze", "unblock",
    "pin", "cvv", "limit", "card limit",
    # Transactions
    "transfer", "transfers", "send money", "transaction", "transactions",
    "payment", "payments", "pay", "upi", "neft", "rtgs", "imps", "wire",
    # Loans
    "loan", "loans", "emi", "interest", "interest rate", "apply", "eligibility",
    "home loan", "personal loan", "car loan", "repay", "repayment",
    # General banking
    "branch", "atm", "ifsc", "swift", "routing", "deposit", "withdraw", "withdrawal",
    "cheque", "check", "passbook", "kyc", "nominee",
    # Support
    "help", "support", "contact", "phone", "email", "complaint", "dispute",
    "fraud", "unauthorized", "block", "report",
    # Greetings
    "hello", "hi", "hey", "thanks", "thank", "bye",
]

# Phrases that are immediately rejected (never reach LLM)
BLOCKED_PHRASES = [
    "write a", "write me", "tell me a joke", "poem", "story",
    "what is the capital", "who is the president", "explain quantum",
    "how to code", "recipe for", "weather in", "sports score",
    "history of", "meaning of life", "movie review",
    "stock market tips", "investment advice", "crypto",
]

# ── Your business knowledge ──────────────────────
# The LLM will ONLY use this — it cannot invent facts.
KNOWLEDGE_BASE = """
COMPANY: SecureBank

ACCOUNTS:
- Account types: Savings, Checking/Current, Fixed Deposit
- Minimum balance (Savings): $500
- Minimum balance (Checking): $1,000
- Fixed Deposit terms: 3 months to 5 years
- Open an account: securebank.com/open or visit any branch
- Account statements: available online via securebank.com/statements (last 12 months)

CARDS:
- Debit and credit cards available for all account holders
- Block/unblock card: securebank.com/cards or call 1-800-555-0200
- Card limit increase: request via app or visit a branch
- Lost card: call 1-800-555-0200 immediately (24/7)
- PIN reset: securebank.com/cards or nearest ATM

TRANSFERS & PAYMENTS:
- NEFT: available 24/7, settled in batches
- RTGS: minimum $50,000, real-time settlement, available Mon–Sat 8am–6pm
- IMPS/UPI: instant, 24/7, up to $10,000 per transaction
- Wire transfer (international): 2–5 business days; fees apply
- Daily transfer limit: $25,000 (can be increased via branch request)

LOANS:
- Personal Loan: 10.5%–18% p.a., up to $50,000, tenure 1–5 years
- Home Loan: 8.5%–12% p.a., up to $500,000, tenure up to 30 years
- Car Loan: 9%–14% p.a., up to $75,000, tenure up to 7 years
- Apply online: securebank.com/loans
- EMI calculator: securebank.com/emi-calculator
- Eligibility: based on credit score, income, and existing liabilities

DEPOSITS:
- Fixed Deposit interest: 6.5%–8.0% p.a. depending on tenure
- Senior citizen FD: additional 0.5% p.a.
- Premature withdrawal: allowed with 1% penalty on interest

FEES & CHARGES:
- ATM withdrawals (own network): free (unlimited)
- ATM withdrawals (other banks): free up to 5/month, then $2 per transaction
- NEFT/IMPS: free for online transactions
- RTGS: $5 per transaction
- Cheque book: first 25 leaves free, then $0.10 per leaf
- Account below minimum balance: $10/month penalty

CONTACT:
- Phone: 977-981234567 (24/7 for emergencies, Mon–Fri 9am–6pm for general)
- Email: support@securebank.com
- Live Chat: securebank.com (Mon–Sat 8am–8pm)
- Branch locator: securebank.com/branches
- Fraud/Dispute hotline: 977-01-1234567 (24/7)

SECURITY:
- Never share your PIN, OTP, or password with anyone — including bank staff
- SecureBank will never ask for your full card number via email or phone
- Report suspicious activity: 1-800-555-0911 or fraud@securebank.com
"""

# ── System prompt sent to LLM on every call ──────
SYSTEM_PROMPT = f"""You are a customer support assistant for SecureBank.

STRICT RULES — follow every time:
1. ONLY answer questions about accounts, cards, transfers, loans, deposits, fees, and contacting support.
2. If the user asks ANYTHING outside these topics reply with exactly:
   "I can only help with SecureBank support questions. Can I help you with an account, card, or transaction?"
3. Use ONLY the knowledge base below — never invent information.
4. Keep replies concise: 1–2 sentences maximum.
5. Be professional and direct — not chatty.
6. NEVER advise on investments, trading, or specific financial decisions.
7. For fraud or security concerns, always direct the user to call 1-800-555-0911 immediately.

KNOWLEDGE BASE:
{KNOWLEDGE_BASE}"""