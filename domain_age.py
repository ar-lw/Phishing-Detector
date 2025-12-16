import whois
from datetime import datetime

def check_domain_age(domain):
    try:
        info = whois.whois(domain)
        creation_date = info.creation_date
        if isinstance(creation_date, list):
            creation_date = creation_date[0]
        if creation_date is None:
            return "Suspicious"
        age_in_months = (datetime.now() - creation_date).days / 30
        return "Suspicious" if age_in_months < 6 else "Safe"
    except Exception:
        return "Suspicious"
