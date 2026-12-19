def tarkista_loyto(tuote):
    nimi = tuote["nimi"]
    hinta = float(tuote["hinta"])
    arvo = float(tuote["markkina_arvo"])
    tyyppi = tuote["tyyppi"]

    if arvo <= 0:
        return None

    # Korttien markkina-arvon pitää ylittää 20 euroa
    if tyyppi == "kortti" and arvo <= 20:
        return None

    alennus = (1 - hinta / arvo) * 100

    if alennus >= 80:
        return (
            f"🚨 POKÉMON-LÖYTÖ!\n\n"
            f"🃏 Tuote: {nimi}\n"
            f"💰 Myyntihinta: {hinta:.2f} €\n"
            f"💎 Markkina-arvo: {arvo:.2f} €\n"
            f"🔥 Alennus: {alennus:.1f} %\n"
            f"🔗 {tuote['linkki']}"
        )

    return None


# Esimerkkituote testaukseen
tuote = {
    "nimi": "Charizard Pokémon-kortti",
    "hinta": 10,
    "markkina_arvo": 100,
    "tyyppi": "kortti",
    "linkki": "https://www.vinted.fi"
}

tulos = tarkista_loyto(tuote)

if tulos:
    print(tulos)
else:
    print("Ei riittävän halpaa löytöä.")
