SUSPICIOUS_KEYWORDS = [
    "login", "verify", "secure", "bank", "account",
    "update", "confirm", "password", "signin"
]

def check_keywords(url):
    for word in SUSPICIOUS_KEYWORDS:
        if word.lower() in url.lower():
            return "Suspicious"
    return "Safe"
