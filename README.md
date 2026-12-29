# Security Event API Monitor 2.0

## Projektbeskrivning

Security Event API Monitor är ett Pythonbaserat säkerhetsverktyg
som hämtar, validerar och analyserar simulerade säkerhetshändelser
från ett lokalt HTTP-API.

Programmet identifierar misstänkta inloggningsmönster utifrån
två definierade säkerhetsregler och presenterar resultatet
i en färgkodad terminalrapport.

Syftet är att automatisera granskningen av säkerhetshändelser
och underlätta identifieringen av potentiella säkerhetsavvikelser.

Projektet har utvecklats inom kursen Programmering och
Automation för Säkerhet på utbildningen Cyber Security Engineer.

## Teknologier

- Python
- Requests
- JSON
- HTTP
- Git och GitHub
- Visual Studio Code

## Projektstruktur

- `main.py` – Samordnar datainhämtning, analys och rapportering.
- `api_client.py` – API-kommunikation, felhantering och validering.
- `analyzer.py` – Analys av säkerhetshändelser och säkerhetskontroller.
- `report.py` – Färgkodad terminalrapport och felmeddelanden.
- `test_analyzer.py` – Automatiserade tester av säkerhetskontrollerna.
- `api_data/security_events.json` – Simulerade säkerhetshändelser.
- `api_data/invalid_structure.json` – Testdata med felaktig datastruktur.
- `requirements.txt` – Projektets Pythonberoenden.
- `.gitignore` – Filer som undantas från versionshantering.
- `README.md` – Projektdokumentation.

## Säkerhetskontroller

### 1. Upprepade misslyckade inloggningsförsök

Identifierar IP-adresser som registrerat minst fem misslyckade
inloggningsförsök.

Kontrollen kan identifiera mönster som tyder på brute force-angrepp.

Gränsvärde: `MAX_FAILED_LOGINS = 5`

### 2. Potentiellt password spraying-angrepp

Identifierar IP-adresser med misslyckade inloggningsförsök
mot minst tre unika användarkonton.

Upprepade försök mot samma användarkonto räknas endast en gång
vid beräkningen av antalet unika konton.

Gränsvärde: `MIN_UNIQUE_USERS = 3`

Båda säkerhetskontrollerna analyserar händelser av typen
`LOGIN_FAILED`. Identifierade avvikelser behöver undersökas
vidare för att avgöra om ett angrepp har inträffat.

## Installation

### Systemkrav

- Python 3 (testat med Python 3.14.2)
- pip
- Terminal med stöd för ANSI-färgkoder

Installationsinstruktionerna nedan är avsedda för macOS och Linux.

### Installera beroenden

Öppna en terminal i projektmappen.

Skapa och aktivera en virtuell miljö och installera
projektets beroenden.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Starta programmet

### 1. Starta den lokala HTTP-servern

Kör följande kommando från projektmappen.

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory api_data
```

Servern körs på `http://127.0.0.1:8000/`.

Låt terminalen vara öppen medan programmet används.

### 2. Starta säkerhetsanalysen

Öppna en separat terminal i projektmappen, aktivera
den virtuella miljön och kör programmet.

```bash
source .venv/bin/activate
python3 main.py
```

## Presentation av analysresultatet

Programmet presenterar analysresultatet i en färgkodad
terminalrapport med följande avsnitt.

- OVERALL STATUS – Övergripande analysstatus.
- SYSTEM STATUS – API-anslutning, HTTP-status och antal mottagna händelser.
- EVENT ANALYSIS – Inloggningsstatistik och antal unika IP-adresser.
- SECURITY CHECK 1 – Upprepade misslyckade inloggningsförsök.
- SECURITY CHECK 2 – Potentiella password spraying-angrepp.
- SUMMARY – Sammanfattning av genomförda kontroller och observationer.
- ERROR REPORT – Felinformation vid misslyckad analys.

### Färgmarkeringar

| Färg | Betydelse |
|---|---|
| 🟢 Grön | Lyckad operation eller inga identifierade avvikelser |
| 🟡 Gul | Säkerhetsobservation som kräver uppmärksamhet |
| 🔴 Röd | Tekniskt fel eller misslyckad analys |

### Exempel på analysresultat

Med projektets ursprungliga testdata förväntas följande resultat.

| Kontroll | Resultat |
|---|---|
| Mottagna säkerhetshändelser | 12 |
| Lyckade inloggningar | 3 |
| Misslyckade inloggningar | 9 |
| Unika IP-adresser | 3 |
| Genomförda säkerhetskontroller | 2 |
| Säkerhetsobservationer | 1 |

IP-adressen `192.0.2.10` genererar en varning på grund av
sex misslyckade inloggningsförsök.

## Felhantering

Programmet använder `try` och `except` för att hantera
förväntade kommunikationsfel och problem med inkommande data.

HTTP-förfrågningar genomförs med en timeout på fem sekunder.

| Resultat | Beskrivning |
|---|---|
| SUCCESS | API-anrop och validering lyckades. |
| CONNECTION_ERROR | Anslutningen till servern misslyckades. |
| TIMEOUT | Tidsgränsen för anslutning eller läsning överskreds. |
| HTTP_ERROR | Servern returnerade ett HTTP-fel. |
| INVALID_JSON | Svaret innehåller ogiltig JSON. |
| INVALID_DATA | Informationen har felaktig struktur, saknade nycklar eller ogiltiga värden. |

Vid fel avbryts analysen och en felrapport presenteras
i terminalen. En misslyckad analys ska inte tolkas som
att säkerhetsmiljön är fri från avvikelser.

## Validering

Funktionen `validate_events()` kontrollerar att API-svaret
har den datastruktur och de datatyper som programmet förväntar sig.

Följande kontroller genomförs.

- Informationen ska vara en lista.
- Varje säkerhetshändelse ska vara en dictionary.
- Samtliga obligatoriska nycklar ska finnas.
- ID ska vara ett heltal.
- Obligatoriska textvärden får inte vara tomma eller
  enbart innehålla blanksteg.

### Obligatoriska nycklar

| Nyckel | Datatyp | Beskrivning |
|---|---|---|
| id | int | Händelsens ID |
| timestamp | str | Tidpunkt för händelsen |
| event_type | str | Typ av säkerhetshändelse |
| username | str | Användarnamn |
| source_ip | str | Källans IP-adress |

Om en säkerhetshändelse inte uppfyller valideringskraven
underkänns hela datamängden och resultatet `INVALID_DATA` returneras.

## Automatiserade tester

Projektet innehåller nio automatiserade tester i `test_analyzer.py`.
Testerna använder Pythons inbyggda `assert` för att verifiera
att funktionerna returnerar förväntade resultat.

Testerna kontrollerar bland annat:

- Räkning av misslyckade inloggningsförsök.
- Säkerhetskontrollernas gränsvärden.
- Hantering av unika användarkonton och dubbletter.
- Att lyckade inloggningar ignoreras av säkerhetskontrollerna.

### Kör testerna

Aktivera den virtuella miljön och kör följande kommandon
i projektmappen.

```bash
source .venv/bin/activate
python3 test_analyzer.py
```

Den lokala HTTP-servern behöver inte vara igång eftersom
testerna använder simulerade indata direkt i testfilen.

Vid godkända tester visas `PASS` i terminalen.
Om ett test misslyckas genereras ett `AssertionError`.

## Testresultat

Totalt har 19 testfall genomförts och dokumenterats
under utvecklingen av version 2.0.

| Testområde | Antal tester | Status |
|---|---|---|
| Räkning av misslyckade inloggningar | 1 | Godkänt |
| Gränsvärden för säkerhetskontroll 1 | 3 | Godkänt |
| Unika användarkonton och säkerhetskontroll 2 | 5 | Godkänt |
| Manuell verifiering av rapportmodulen | 5 | Godkänt |
| Integrationstester | 2 | Godkänt |
| Validering och regressionstest | 3 | Godkänt |
| **Totalt** | **19** | **Godkänt** |

Detaljerade testfall, förväntade resultat och faktiska
resultat redovisas i examinationsrapporten.

## Begränsningar

- Programmet använder simulerade säkerhetshändelser från
  en lokal HTTP-tjänst.
- Säkerhetskontrollerna använder fasta gränsvärden.
- Analysen omfattar hela den mottagna datamängden utan
  tidsbaserad filtrering.
- IP-adresser och tidsstämplar valideras som icke-tomma
  strängar, men deras specifika format kontrolleras inte.
- En ogiltig säkerhetshändelse medför att hela datamängden
  underkänns.
- En tom lista kan resultera i en rapport utan observationer,
  trots att det saknas händelser att analysera.
- Felhantering för timeout och ogiltig JSON är implementerad
  men har ännu inte verifierats praktiskt.

Säkerhetskontrollerna identifierar misstänkta mönster.
Ytterligare undersökning krävs för att fastställa om
ett angrepp har inträffat.

## Användning av AI

ChatGPT har använts som teknisk handledare och utvecklingsstöd
under projektets genomförande.

AI har bland annat använts för:

- Kravanalys och planering.
- Diskussion om kodstruktur och tekniska lösningar.
- Förklaring av Pythonfunktioner och programmeringsprinciper.
- Felsökning och kodgranskning.
- Utformning av testfall.
- Strukturering och formulering av dokumentation.

Kodförslag har granskats och funktionaliteten har verifierats
genom automatiserade och manuella tester.

En mer detaljerad redovisning av AI-användningen finns
i examinationsrapporten.