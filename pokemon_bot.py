import os
import json
import urllib.parse
import urllib.request
from pathlib import Path

from hintavertailu import tarkista_loyto

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

TIEDOSTO = Path("ilmoitukset.json")
HISTORIA = Path("lahetetyt.json")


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
        raise RuntimeError("Telegram-lahetys epaonnistui")


def kasittele_ilmoitukset():
    if not TIEDOSTO.exists():
        print("Ilmoitustiedostoa ei loydy.")
        return

    with TIEDOSTO.open("r", encoding="utf-8") as f:
        tuotteet = json.load(f)

    if not isinstance(tuotteet, list):
        raise ValueError("Ilmoitusten pitaa olla lista.")

    if HISTORIA.exists():
        with HISTORIA.open("r", encoding="utf-8") as f:
            lahetetyt = set(json.load(f))
    else:
        lahetetyt = set()

    for tuote in tuotteet:
        try:
            linkki = tuote["linkki"]

            if not linkki:
                continue

            if linkki in lahetetyt:
                continue

            viesti = tarkista_loyto(tuote)

            if viesti:
                laheta_telegram(viesti)
                lahetetyt.add(linkki)
                print("Loyto lahetetty!")

        except (KeyError, TypeError, ValueError) as virhe:
            print("Virheellinen ilmoitus:", virhe)

    with HISTORIA.open("w", encoding="utf-8") as f:
        json.dump(
            sorted(lahetetyt),
            f,
            ensure_ascii=False,
            indent=2
        )


if __name__ == "__main__":
    kasittele_ilmoitukset()
