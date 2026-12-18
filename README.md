# Security Event API Monitor 1.0

## Projektbeskrivning

Security Event API Monitor 1.0 är ett Pythonprogram som hämtar simulerade säkerhetshändelser från ett lokalt HTTP-API.

Programmet använder biblioteket `requests` för att skicka en HTTP GET-förfrågan, kontrollera svarets statuskod och läsa JSON-data.

Resultatet presenteras i terminalen och visar bland annat antal mottagna händelser samt information om den första säkerhetshändelsen.

## Tekniker och verktyg

- Python 3
- Requests
- HTTP och REST-principer
- JSON
- Virtuell Pythonmiljö (`venv`)
- Git och GitHub
- Visual Studio Code

## Projektstruktur

```text
security-event-api-monitor/
├── api_data/
│   └── security_events.json
├── api_client.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Filerna har följande funktioner:**

- `main.py` – Startar programmet och presenterar resultatet.
- `api_client.py` – Hämtar data från API:et med `requests`.
- `security_events.json` – Innehåller 12 simulerade säkerhetshändelser.
- `requirements.txt` – Innehåller projektets Pythonberoenden.
- `.gitignore` – Förhindrar att exempelvis den virtuella miljön och `.env`-filer versionshanteras.

## Installation

Projektet kräver Python 3.

Öppna en terminal i projektmappen.

**1. Skapa en virtuell miljö:**

```bash
python3 -m venv .venv
```

**2. Aktivera miljön på macOS/Linux:**

```bash
source .venv/bin/activate
```

**3. Installera beroenden:**

```bash
python3 -m pip install -r requirements.txt
```

## Starta programmet

**1. Starta den lokala HTTP-servern:**

Kör följande kommando från projektmappen:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory api_data
```

Servern körs på `http://127.0.0.1:8000/`.

**2. Öppna en separat terminal och kör programmet:**

```bash
python3 main.py
```

Programmet kan även köras med funktionen **Run Python File** i Visual Studio Code, förutsatt att rätt Pythonmiljö är vald.

## Exempel på resultat

```text
--- SECURITY EVENT API MONITOR 1.0 ---
API connection: SUCCESS
HTTP status: 200
Received events: 12
Data type: list
Event ID: 1
Username: admin01
Type: LOGIN_FAILED
Source IP: 192.0.2.10
```

## Funktionalitet

Programmet:

1. Skickar en HTTP GET-förfrågan till det lokala API:et.
2. Använder en timeout för att begränsa hur länge förfrågan får vänta.
3. Kontrollerar HTTP-svaret med `raise_for_status()`.
4. Omvandlar JSON-svaret till Pythondata.
5. Hämtar HTTP-statuskod och säkerhetshändelser.
6. Skriver ut resultatet i terminalen.

## Tester

Följande tester har genomförts:

**Test 1 – Fungerande API**

Programmet anslöt till den lokala servern och tog emot 12 säkerhetshändelser.

Resultat: `HTTP 200 OK`.

**Test 2 – Avstängd server**

HTTP-servern stoppades och programmet kördes igen.

Resultat: `requests.exceptions.ConnectionError`.

**Test 3 – Felaktig URL**

Servern startades igen, men programmets URL ändrades till en JSON-fil som inte existerade.

Resultat: `requests.exceptions.HTTPError: 404 Client Error`.

Efter testerna återställdes den korrekta URL:en och programmets funktion verifierades på nytt.

## Felhantering och begränsningar

Programmet använder `raise_for_status()` för att upptäcka HTTP-fel.

Anslutningsfel och HTTP-fel orsakar i nuvarande version undantag som skrivs ut i terminalen. Programmet har ännu ingen egen `try/except`-hantering för dessa situationer.

Säkerhetshändelserna är simulerade och hämtas från en lokal JSON-fil, inte från ett externt säkerhetssystem.

## Versionshantering

Projektet versionshanteras med Git och lagras i ett privat GitHub-repository.

Den virtuella Pythonmiljön och andra onödiga lokala filer exkluderas med `.gitignore`.

## Användning av AI

AI har använts som stöd under arbetet med att förstå Python, HTTP, JSON, felsökning och dokumentation.

Programmet har byggts och testats stegvis i Visual Studio Code, med praktiska kontroller av både fungerande anslutning och olika felsituationer.

## Sammanfattning

Projektet har gett praktisk erfarenhet av att arbeta med API-anrop i Python, hantera JSON-data, använda externa bibliotek och tolka HTTP-statuskoder.

Det har också visat skillnaden mellan anslutningsfel och HTTP-fel samt hur Git och GitHub används för versionshantering.
