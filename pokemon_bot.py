import os
import json
import urllib.parse
import urllib.request

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

message = (
    "✅ Pokémon Deal Hunter toimii!\n\n"
    "🇫🇮 Alue: Suomi\n"
    "🃏 Korttien arvo: yli 20 €\n"
    "💰 Hälytysraja: 80 %\n"
    "🎬 Pokémon DVD: 1, 2 ja 3\n\n"
    "🔔 Telegram-yhteys toimii."
)

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = urllib.parse.urlencode({
    "chat_id": CHAT_ID,
    "text": message
}).encode()

with urllib.request.urlopen(url, data=data, timeout=20) as response:
    result = json.load(response)

if not result.get("ok"):
    raise RuntimeError("Telegram-viestin lähetys epäonnistui")

print("Telegram-testiviesti lähetetty!")
