import os
import random
from datetime import datetime

OUT_DIR = "side_gigs"

SWISH_GIGS = [
    {
        "namn": "1-sidig QR-meny för café, pizzeria eller matställe",
        "pris": "300–600 kr via Swish",
        "tid": "30–60 min per kund",
        "forsta_steg": "0 kr (gratis statisk hosting + QR-länk)",
        "forklaring": (
            "Många mindre matställen har en gammal PDF-meny eller ingen mobilvänlig meny alls. "
            "Du bygger en snabb, mobilvänlig menysida med priser, öppettider och klickbart nummer, "
            "och ger dem en QR-kod/länk de kan skriva ut eller lägga i profilen. Betalning tas via Swish "
            "(helst hälften vid start eller direkt vid färdig demo)."
        ),
        "kort_pitch": (
            "Hej! Jag har byggt ett snabbt mobilförslag på en digital meny med QR-kod åt er så gäster "
            "lätt ser priser och tider i mobilen. Vill ni se hur det ser ut? Priset är {pris} via Swish."
        ),
    },
    {
        "namn": "Enkel 1-sidig demosida för lokal verksamhet",
        "pris": "500–1 200 kr via Swish",
        "tid": "45–90 min per sida",
        "forsta_steg": "0 kr (länk/fil först, egen domän vid behov)",
        "forklaring": (
            "Lokala företag utan hemsida tappar kunder som bara kollar Google eller karta snabbt. "
            "Du sätter ihop en ren landningssida med tydlig rubrik, tjänster/priser, adress, öppettider "
            "och kontaktknapp, visar en live-länk först och tar betalt via Swish när de vill ha den klar."
        ),
        "kort_pitch": (
            "Hej! Jag fixade en enkel och tydlig förhandsvisning på en mobilanpassad sida för er med "
            "tjänster, tider och kontakt. Säg till om ni vill ha den live så löser vi det smidigt via Swish."
        ),
    },
    {
        "namn": "Snabb text-, rubrik- och annonsstädning",
        "pris": "150–350 kr via Swish",
        "tid": "15–30 min per jobb",
        "forsta_steg": "0 kr",
        "forklaring": (
            "Många har röriga beskrivningar till sina tjänster, inlägg eller annonser som låter otydliga. "
            "Du använder AI som grund, finslipar svenskan så den låter naturlig och säljande, och levererar "
            "2–3 tydliga varianter som kunden kan klistra in direkt. Enkelt att leverera snabbt mot Swish."
        ),
        "kort_pitch": (
            "Hej! Jag kan snygga till era texter och rubriker så de blir tydligare och mer lockande för "
            "kunder på under en timme – {pris} via Swish."
        ),
    },
    {
        "namn": "Färdig bild- eller omslagsmall till inlägg/profil",
        "pris": "200–450 kr via Swish",
        "tid": "20–45 min per paket",
        "forsta_steg": "0 kr",
        "forklaring": (
            "Småföretag och kreatörer behöver ofta rena omslagsbilder, erbjudandekort eller profilbilder "
            "men har inte tid att designa själva. Du tar fram en tydlig bild/mall, rensar bort textröra "
            "och levererar färdiga format för mobil och skärm mot Swish."
        ),
        "kort_pitch": (
            "Hej! Jag kan ta fram ett par rena, snygga bilder/mallar anpassade för era inlägg eller "
            "profil – {pris} via Swish."
        ),
    },
    {
        "namn": "Kompakt studie- eller översiktsblad (digitalt)",
        "pris": "100–250 kr via Swish",
        "tid": "20–40 min per blad",
        "forsta_steg": "0 kr",
        "forklaring": (
            "Elever och studenter fastnar ofta i långa anteckningar innan prov. Du sammanfattar ett "
            "avgränsat område till tydliga punkter, nyckelbegrepp och snabba minnesstöd som går att "
            "läsa på mobilen direkt efter Swish-betalning."
        ),
        "kort_pitch": (
            "Hej! Jag har gjort en kort och tydlig sammanfattning med nyckelpunkter och exempel – "
            "{pris} via Swish om du vill ha hela."
        ),
    },
]

STILAR = [
    "ren och modern med hög kontrast",
    "mörk och stilren med tydliga rubriker",
    "ljus, luftig och lättläst i mobilen",
]


def build_output() -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    vald_gig = random.choice(SWISH_GIGS)
    andra_gig = [g for g in SWISH_GIGS if g["namn"] != vald_gig["namn"]]
    bonus_gig = random.choice(andra_gig)
    stil = random.choice(STILAR)

    pitch = vald_gig["kort_pitch"].format(pris=vald_gig["pris"])

    return f"""# Snabba Digitala Swish-Gig & AI-Prompter ({now})

## Dagens huvudgig: {vald_gig["namn"]}
* **Upplägg / Pris:** {vald_gig["pris"]}
* **Tidsåtgång:** {vald_gig["tid"]}
* **Startkostnad:** {vald_gig["forsta_steg"]}

### Hur det funkar i praktiken
{vald_gig["forklaring"]}

### Kort meddelande att skicka (Swish-upplägg)
> {pitch}

---

## Bonusgig att ha i bakfickan: {bonus_gig["namn"]}
* **Upplägg / Pris:** {bonus_gig["pris"]}
* **Tidsåtgång:** {bonus_gig["tid"]}
* **Kort förklaring:** {bonus_gig["forklaring"]}

---

## Färdiga AI-prompter för att göra jobbet snabbt

### 1. Prompt för att bygga utkastet snabbt
> Skapa ett färdigt, rent och {stil} utkast för "{vald_gig["namn"]}".
> Håll språket på naturlig svenska, undvik krångliga fackord och gör det lätt att läsa i mobilen.
> Ge mig färdig text/struktur direkt så jag kan anpassa och leverera snabbt.

### 2. Prompt för bild eller visuell layout
> Skapa en {stil} visuell idé / bildprompt för "{vald_gig["namn"]}".
> Fokus på tydlig struktur, bra läsbarhet, ren bakgrund och inga röriga detaljer eller oläslig text.

### 3. Prompt för att förbättra & korta ner innan leverans
> Granska detta utkast som en kritisk kund:
> 1) Vad är otydligt eller för långt?
> 2) Hur gör vi det snabbare att förstå på 5 sekunder?
> 3) Skriv en förbättrad version direkt som jag kan skicka till kunden.
> [Klistra in utkastet här]
"""


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "dagens_gig_och_prompter.md")
    content = build_output()
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Klart! Skrev {out_path}")


if __name__ == "__main__":
    main()
