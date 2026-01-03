import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

# grab api key from .env
API_KEY = os.getenv("HUBSPOT_KEY")
API_BASE = "https://api.hubapi.com"

# headers for api calls
def headers():
    return {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }


# delay between api calls
def wait_a_bit():
    time.sleep(0.2)


# create a new contact
def create_contact(email, first_name, last_name):
    
    url = f"{API_BASE}/crm/v3/objects/contacts"
    
    payload = {
        "properties": {
            "email": email,
            "firstname": first_name,
            "lastname": last_name
        }
    }
    
    print(f"Creating contact: {first_name} {last_name}...")
    
    resp = requests.post(url, headers=headers(), json=payload)
    resp.raise_for_status()
    
    result = resp.json()
    print(f"  -> Created! ID: {result['id']}")
    
    return result

# create a new company
def create_company(name, domain):
    
    url = f"{API_BASE}/crm/v3/objects/companies"
    
    payload = {
        "properties": {
            "name": name,
            "domain": domain
        }
    }
    
    print(f"Creating company: {name}...")
    
    resp = requests.post(url, headers=headers(), json=payload)
    resp.raise_for_status()
    
    result = resp.json()
    print(f"  -> Created! ID: {result['id']}")
    
    return result

# link contact to company
def link_contact_to_company(contact_id, company_id):
    
    url = f"{API_BASE}/crm/v3/objects/contacts/{contact_id}/associations/companies/{company_id}/contact_to_company"

    print("Linking contact to company...")
    
    resp = requests.put(url, headers=headers())
    resp.raise_for_status()
    
    print("  -> Linked!")


def main():
    # check if we have the api key
    if not API_KEY:
        print("Couldn't find HUBSPOT_KEY. Make sure you have a .env file with your token.")
        return

    
    try:
        # create the contact first
        contact = create_contact(
            email="Akif.Oeztuerk@octoenergy.com",
            first_name="Akif",
            last_name="Oeztuerk"
        )
        
        wait_a_bit()
        
        # then create the company
        company = create_company(
            name="Octopus Energy Germany GmbH",
            domain="octopusenergy.de"
        )
        
        wait_a_bit()
        
        # finally link them together
        link_contact_to_company(contact["id"], company["id"])
        
        print("\n--- All done! ---")
        print(f"Contact: {contact['id']}")
        print(f"Company: {company['id']}")
        print("Association created successfully.\n")
        
    except requests.exceptions.HTTPError as err:
        print(f"\nAPI error: {err}")
        if err.response is not None:
            print(f"Response: {err.response.text}")
    except Exception as err:
        print(f"\nSomething went wrong: {err}")


if __name__ == "__main__":
    main()
