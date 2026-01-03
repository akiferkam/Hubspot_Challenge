# HubSpot API Challenge

Simple script that creates a Contact and Company in HubSpot, then links them.

## What it does

1. Creates a contact (email, name)
2. Creates a company (name, domain)  
3. Links them together

Waits 200ms between each API call (rate limiting).

## Setup

Make sure you have Python 3.8+ installed.

```bash
# install the packages
pip install -r requirements.txt

# copy env template and add your token
copy .env.example .env
```

Then open `.env` and paste your HubSpot API token there.

## Getting the API token

1. Go to developers.hubspot.com and sign up
2. Create a test account in your dashboard
3. Go to Settings > Integrations > Private Apps
4. Create a new app (I called mine "Coding Challenge")
5. Add these scopes: `crm.objects.contacts` and `crm.objects.companies` (read & write)
6. Copy the access token

## Running it

```bash
python main.py
```

Should look something like this:

```
--- HubSpot API Challenge ---

Creating contact: Akif Emre...
  -> Created! ID: 123456

Creating company: Acme Solutions GmbH...
  -> Created! ID: 789012

Linking contact to company...
  -> Linked!

--- All done! ---
```

## Changing the data

Edit `main.py` if you want to use different names:

```python
contact = create_contact(
    email="your.email@example.com",
    first_name="NewName",
    last_name="NewLastName"
)

company = create_company(
    name="New Company",
    domain="new-domain.com"
)
```

## Files

```
hubspot-challenge/
├── main.py           # the script
├── requirements.txt  # dependencies
├── .env.example      # template for api key
├── .gitignore        # ignores .env etc
└── README.md         # this file
```

## Troubleshooting

- **409 error**: contact with that email probably already exists
- **401 error**: check your api token
- **HUBSPOT_KEY not found**: make sure .env file exists with your token

## Notes

- dont commit your .env file (its in gitignore already)
- uses HubSpot CRM API v3

---

Made for the Working Student (IT/CRM) challenge at Energy Metering.

## Troubleshooting

| Error | Solution |
|-------|----------|
| `HUBSPOT_KEY not found` | Create `.env` file with your API token |
| `401 Unauthorized` | Check if your token is valid and has correct scopes |
| `409 Conflict` | Contact with same email already exists |
| `429 Too Many Requests` | Rate limit exceeded, wait and retry |

## Author

Created for the Working Student (IT/CRM) coding challenge.

## License

MIT
