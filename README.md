# Security Event API Monitor 1.1

## Projektbeskrivning

Security Event API Monitor är ett Pythonprogram som hämtar och validerar simulerade säkerhetshändelser från ett lokalt API.

Version 1.1 bygger vidare på version 1.0 med förbättrad felhantering, validering av JSON-data och tydligare resultatmeddelanden.

## Teknologier

- Python
- Requests
- JSON
- HTTP
- Git och GitHub
- Visual Studio Code

## Projektstruktur

- `main.py` – Programmets huvudfil och presentation av resultat.
- `api_client.py` – API-kommunikation, felhantering och validering.
- `api_data/security_events.json` – Simulerade säkerhetshändelser.
- `api_data/invalid_structure.json` – Testdata med felaktig datastruktur.
- `requirements.txt` – Projektets beroenden.
- `.gitignore` – Filer som undantas från versionshantering.
- `README.md` – Projektdokumentation.

## Installation

Skapa och aktivera en virtuell miljö:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Starta programmet

Starta den lokala HTTP-servern:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory api_data
```

Öppna en separat terminal, aktivera den virtuella miljön och kör programmet:

```bash
source .venv/bin/activate
python3 main.py
```

## Felhantering

Programmet använder try/except för att hantera undantag och returnera tydliga resultat istället för att krascha vid förväntade API-fel.

| Resultat         | Beskrivning                                                             |
| ---------------- | ----------------------------------------------------------------------- |
| SUCCESS          | API-anrop och validering lyckades.                                      |
| CONNECTION_ERROR | Anslutningen till servern misslyckades.                                 |
| TIMEOUT          | Tidsgränsen för anslutning eller läsning överskreds.                    |
| HTTP_ERROR       | Servern returnerade ett HTTP-fel.                                       |
| INVALID_JSON     | Svaret innehåller ogiltig JSON.                                         |
| INVALID_DATA     | Informationen har felaktig struktur eller saknar obligatoriska nycklar. |

Vid misslyckade API-anrop returneras `None` istället för säkerhetshändelser. Avsaknad av information ska inte tolkas som att säkerhetsmiljön är säker.

## Validering

Funktionen `validate_events()` kontrollerar att informationen är en lista, att varje säkerhetshändelse är en dictionary och att samtliga obligatoriska nycklar finns.

Obligatoriska nycklar:

- id
- timestamp
- event_type
- username
- source_ip

Programmet hanterar även tomma listor utan att försöka läsa ett objekt som inte finns.

## Testresultat

| Test                          | Förväntat resultat     | Faktiskt resultat      |
| ----------------------------- | ---------------------- | ---------------------- |
| Fungerande API                | SUCCESS, HTTP 200      | SUCCESS, HTTP 200      |
| Avstängd server               | CONNECTION_ERROR       | CONNECTION_ERROR       |
| Felaktig URL                  | HTTP_ERROR, HTTP 404   | HTTP_ERROR, HTTP 404   |
| Ogiltig JSON                  | INVALID_JSON           | Ej testat              |
| Felaktig JSON-struktur        | INVALID_DATA, HTTP 200 | INVALID_DATA, HTTP 200 |
| Saknade obligatoriska nycklar | INVALID_DATA, HTTP 200 | INVALID_DATA, HTTP 200 |
| Timeout                       | TIMEOUT                | Ej testat              |
| Tom lista                     | SUCCESS, 0 händelser   | Ej testat              |
| Regressionstest               | SUCCESS, 12 händelser  | SUCCESS, 12 händelser  |

## Begränsningar

Programmet kontrollerar att obligatoriska nycklar finns, men validerar inte deras värden eller individuella datatyper.

Felhantering för timeout och ogiltig JSON är implementerad men har ännu inte verifierats praktiskt. Hanteringen av tomma listor har inte heller testats separat.

API:et är lokalt och använder simulerade säkerhetshändelser.

## Användning av AI

AI har använts som stöd vid felsökning, kodgranskning, förståelse av programmeringskoncept och dokumentation. Programmets funktionalitet har verifierats genom praktiska tester, med undantag för de testfall som anges som ej testade.

## Sammanfattning

Version 1.1 förbättrar programmets robusthet genom strukturerad felhantering och validering av information från API:et. Programmet kan skilja mellan kommunikationsfel, HTTP-fel, ogiltig JSON och felaktig datastruktur.
