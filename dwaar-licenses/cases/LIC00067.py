import urllib.request

TEMPLATES = {
    "gpl-3.0": "https://www.gnu.org/licenses/gpl-3.0.txt",
    "mit": "https://opensource.org/license/mit",
}


def fetch(key):
    return urllib.request.urlopen(TEMPLATES[key]).read().decode()
