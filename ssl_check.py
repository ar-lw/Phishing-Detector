def check_ssl(url):
    return "Safe" if url.startswith("https://") else "Suspicious"
