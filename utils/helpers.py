def validate_url(url):
    if not url:
        return False
    if not url.startswith(('http://', 'https://')):
        return False
    return True