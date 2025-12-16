from features.domain_age import check_domain_age
from features.ssl_check import check_ssl
from features.url_length import check_url_length
from features.keyword_check import check_keywords
from features.special_chars import check_special_chars
from utils.helpers import extract_domain
def analyze_url(url):
    domain = extract_domain(url)
    results = {
        "Domain Age": check_domain_age(domain),
        "SSL": check_ssl(url),
        "URL Length": check_url_length(url),
        "Keyword Check": check_keywords(url),
        "Special Characters": check_special_chars(url)
    }
    suspicious_count = list(results.values()).count("Suspicious")
    verdict = f"Phishing ({(suspicious_count/5)*100})" if suspicious_count >= 3 else f"Safe ({(suspicious_count/5)*100})"
    results["Final Verdict"] = verdict
    return results
if __name__ == "__main__":
    test_urls = [
        #websites
        "http://allegro.oferta88432.shop"
        #websites
    ]
    for url in test_urls:
        print(f"\n🔍 Analyzing: {url}")
        result = analyze_url(url)
        for k, v in result.items():
            print(f"{k}: {v}")
