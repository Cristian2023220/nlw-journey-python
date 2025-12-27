import requests

payload = {
    "requestor": "Cristian",
    "version": "1.0"
}

response = requests.post("http://api.nodemailer.com/user", json=payload)
if response.status_code == 200:
    acconts = response.json()
    print(acconts)
else:
    raise Exception(f'Could not create Ethereal accont: {response.text}')
