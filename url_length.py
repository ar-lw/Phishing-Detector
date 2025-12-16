def check_url_length(url):
    return "Suspicious" if len(url) > 75 else "Safe"
