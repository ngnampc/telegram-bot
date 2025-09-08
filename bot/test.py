import requests

TELEGRAM_TOKEN = "8233202419:AAGiahP2OZQFGOJ6VrcDGNrbEu0pKtoi3ig"
CHAT_ID = "6023289512"

url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
payload = {"chat_id": CHAT_ID, "text": "Hello 👋 Bot test thành công!"}

response = requests.post(url, data=payload)
print(response.json())