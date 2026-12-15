"""Rule-based scam checker. Works with no API key.
Red flags are based on FTC/FBI common tech-support and impostor scam patterns."""
import re

RED_FLAGS = [
    ("Asks for gift cards", r"gift ?card|itunes card|google play card|steam card"),
    ("Asks for crypto or wire transfer", r"bitcoin|crypto|wire transfer|zelle|western union|bitcoin atm"),
    ("Says to call a phone number about a virus or problem", r"call (us|now|this number|immediately)|1-?8\d\d|toll.?free"),
    ("Claims your computer has a virus", r"virus|infected|malware detected|your computer (is|has been) (locked|compromised)"),
    ("Pretends to be Microsoft, Apple, Amazon, or your bank", r"microsoft|apple support|amazon|geek squad|bank of america|chase|wells fargo|paypal"),
    ("Creates urgency or threats", r"urgent|immediately|within 24 hours|account (will be )?(suspended|closed|locked)|final notice|arrest"),
    ("Asks for a code, password, or remote access", r"verification code|one.?time code|password|anydesk|teamviewer|remote access|let me (into|access)"),
    ("Says you won a prize", r"you('ve| have)? won|winner|prize|lottery|sweepstakes"),
    ("Suspicious link", r"https?://\S+|bit\.ly|tinyurl"),
]

def check(text: str):
    t = text.lower()
    hits = [label for label, pat in RED_FLAGS if re.search(pat, t)]
    if len(hits) >= 2:
        level = "HIGH RISK - very likely a scam"
    elif len(hits) == 1:
        level = "CAUTION - possible scam"
    else:
        level = "No common red flags found (still be careful)"
    return level, hits

ADVICE = [
    "Do not click links or call numbers in the message.",
    "Never give codes, passwords, gift cards, or remote access to anyone who contacted you first.",
    "If it says it is your bank or a company, call the number on the back of your card or on their official website.",
    "Talk to a family member before you pay anything.",
    "Report it at reportfraud.ftc.gov. If you lost money, call the National Elder Fraud Hotline: 1-833-372-8311.",
]
