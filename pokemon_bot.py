import os
import json
import urllib.parse
import urllib.request
from pathlib import Path

from hintavertailu import tarkista_loyto

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

# Ilmoitukset luetaan tästä tiedostosta
TIEDOSTO = Path("ilmoitukset.json")


def laheta_telegram(viesti):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": viesti
    }).encode("utf-8")

    with urllib.request.urlopen(
        url, data=data, timeout=20
    ) as response:
        tulos = json.load(response)

    if not tulos.get("ok"):
        raise RuntimeError("Telegram-lähetys epäonnistui")


def kasittele_ilmoitukset():
    if not TIEDOSTO.exists():
        print("Ilmoitustiedostoa ei vielä ole.")
        return

    with TIEDOSTO.open(
        "r", encoding="utf-8"
    ) as tiedosto:
        tuotteet = json.load(tiedosto)

    if not isinstance(tuotteet, list):
        raise ValueError(
            "Ilmoitusten pitää olla listana."
        )

    # Muistetaan aiemmin ilmoitetut löydöt
    historia = Path("lahetetyt.json")

    if historia.exists():
