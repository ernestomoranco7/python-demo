import requests
resp = requests.get('https://api.github.com')
print('Status:', resp.status_code)
