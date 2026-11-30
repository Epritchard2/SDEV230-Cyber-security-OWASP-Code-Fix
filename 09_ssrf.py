import requests

APPROVED_URLS = {
    'owasp': 'https://top10.owasp.org/2021/',
    'python': 'https://www.python.org/',
}


def fetch_destination(choice):
    if not isinstance(choice, str) or choice not in APPROVED_URLS:
        return 'Choose owasp or python.'
    try:
        with requests.get(APPROVED_URLS[choice], allow_redirects=False,
                          timeout=5) as response:
            if 300 <= response.status_code < 400:
                return 'Redirects are not allowed.'
            response.raise_for_status()
            return response.text
    except requests.RequestException:
        return 'Unable to retrieve the page.'


if __name__ == '__main__':
    print(fetch_destination(input('Choose owasp or python: ').strip()))
