import os
import json
import urllib.parse
import urllib.request

from hintavertailu import tarkista_loyto
TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

tuote = {
    "nimi": "Charizard Pokémon-kortti (TESTI)",
    "hinta": 10,
    "markkina_arvo": 100,
    "tyyppi": "kortti",
    "linkki": "https://www.vinted.fi"
}

viesti = tarkista_loyto(tuote)

if viesti:
    viesti = "🧪 TESTIHÄLYTYS\n\n" + viesti

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": viesti
    }).encode()

    with urllib.request.urlopen(
        url, data=data, timeout=20
    ) as response:
        result = json.load(response)

    if not result.get("ok"):
        raise RuntimeError("Telegram-lähetys epäonnistui")

    print("Testihälytys lähetetty!")
