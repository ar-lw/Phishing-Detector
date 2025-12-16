import re

def check_special_chars(url):
    pattern = r"[@%=&]"
    return "Suspicious" if re.search(pattern, url) else "Safe"
