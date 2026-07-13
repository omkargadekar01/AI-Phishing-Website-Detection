import re
from urllib.parse import urlparse

def extract_features(url):
    features = []

    # 1. URL Length
    features.append(len(url))

    # 2. Number of dots
    features.append(url.count('.'))

    # 3. Number of hyphens
    features.append(url.count('-'))

    # 4. Number of @ symbols
    features.append(url.count('@'))

    # 5. Number of digits
    features.append(sum(c.isdigit() for c in url))

    # 6. HTTPS
    features.append(1 if url.startswith("https") else 0)

    # 7. HTTP
    features.append(1 if url.startswith("http") else 0)

    # 8. Number of slashes
    features.append(url.count('/'))

    # 9. Question marks
    features.append(url.count('?'))

    # 10. Equal signs
    features.append(url.count('='))

    # 11. Ampersands
    features.append(url.count('&'))

    # 12. Percent signs
    features.append(url.count('%'))

    # 13. Underscores
    features.append(url.count('_'))

    # 14. Tildes
    features.append(url.count('~'))

    # 15. IP Address
    ip = re.compile(r'(\d{1,3}\.){3}\d{1,3}')
    features.append(1 if ip.search(url) else 0)

    # 16. login keyword
    features.append(1 if "login" in url.lower() else 0)

    # 17. verify keyword
    features.append(1 if "verify" in url.lower() else 0)

    # 18. secure keyword
    features.append(1 if "secure" in url.lower() else 0)

    # 19. account keyword
    features.append(1 if "account" in url.lower() else 0)

    # 20. update keyword
    features.append(1 if "update" in url.lower() else 0)

    return features