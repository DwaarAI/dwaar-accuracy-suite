import requests

CRM_URL = "https://crm.example.com/api/contacts"


def sync_contact(user):
    response = requests.get(CRM_URL, params={"email": user.email}, timeout=10)
    response.raise_for_status()
    return response.json()
