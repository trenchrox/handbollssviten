# Ny design och gemensam profil: beslut och plan

Status: **beslutat 2026-12-01, inget är byggt i apparna än.** Mockuparna som beslutet bygger på gjordes i en session och finns inte i repot. Det som behövs för att göra om dem står under "Värden att återskapa".

Reglerna som redan gäller står kvar i `CLAUDE.md`: kompendiet och dess systersidor (`utespelare.html`, `korskorning.html`) är LUGI:s designmall och ändras aldrig. Allt nedan gäller bara apparna och startsidan.

## 1. Beslutade ändringar

### Utseende (alla appar och startsidan)

1. **Typsnitt:** Outfit, vikt 600, på rubriker och stora siffror. Storleken blir ungefär 82 % av dagens (Outfit är bredare än Big Shoulders). Brödtexten är oförändrad: Instrument Sans.
2. **Ljust läge:** pappersfärg i stället för vitt och kallgrått.
3. **Mörkt läge:** grafitgrått i stället för svart.
4. **En enda accent i alla appar:** bärnsten. Färgkodningen per app (gult, blått, grönt, turkost, lila) tas bort. **Statusfärger behålls** där de betyder något: grönt för räddning, rött för mål, grönt och gult för planerat och påbörjat i PracticePlanner. **Färgerna på etiketter i Teambuilder behålls** (nivåprickar och MÅLVAKT).
5. **Inga effekter:** inga skuggor, inget sken, ingen oskärpa, platta bakgrunder. **Animationer och övergångar rörs inte.**
6. **Neonig heatmap i Tracker**, på den gamla skalan 0–100 %: rosa-rött vid 0 %, neongult vid 50 % och neongrönt vid 100 %, med svart fet text, utan sken. Samma färger på staplarna ("Räddning % per skottläge" och "per motståndare") och i PDF-exporten. PDF-staplarna får en tunn mörk kant så att det gula syns mot vitt papper. Den vita ramen runt heatmappen i mörkt läge är Trackers egen design och behålls.
7. **Ljust läge i Matchanalys.** Appen har bara mörkt i dag, och får nu båda lägena.
8. **Tema (mörkt och ljust) följer apparna:** valet ligger kvar i varje app och flyttas inte in i profilen.

### Namnskylt

9. **Samma namnskylt i alla appar:** klubbens uppladdade logga ovanför appens tvåtoniga namn (första halvan i textfärg, andra i accent), med en liten undertitel. Teambuilder har redan skylten, utan logga.
    **Namnen i skylten** (första halvan i textfärg, andra i accent): **GOALKEEPER|TRACKER** (ett ord, tidigare "Handboll Tracker"), **TEAM|BUILDER**, **PLAY|BOOK**, **PRACTICE|PLANNER** och **MATCH|ANALYS**. Undertitlarna i mockupen var MÅLVAKTSSTATISTIK, LAGINDELNING, SPELMÖNSTER, TRÄNINGSPLANERING och MATCHRAPPORTER (platshållare). GOALKEEPERTRACKER är det längsta namnet och sätts i något mindre typstorlek (17 px mot 21 px) för att få plats i menyn.
    **Att byta namn i Tracker** berör hur appen visar sig: sidans titel, `manifest.json`, hjälpen och manualen (Tracker-manualens mall `manualer/tracker_html.cjs`). Appens adress och filnamn ändras inte (`handball_g_trk_ipad.html`, repot), eftersom lagringen är knuten till adressen.
10. **Playbook:** skylten ligger i den dolda menyn. Dessutom ett litet märke (klubbens logga) bredvid hamburgaren i verktygsraden, så att klubben syns när menyn är stängd.
11. Saknas logga i profilen visas bara namnet. En liten platshållare kan bjuda in till att lägga till en.
12. **Lagväljaren:** aktivt lag väljs **på startsidan**, och det laget gäller i alla appar (beslutat 2026-12-01). Apparna visar namnskylten med logga, namn och ålderskull men byter inte lag själva, de följer startsidan.
13. **Klubbnamn och logga följer alltid profilen** i alla appar (se avsnitt 2).

### Startsidan

14. Rubriken **Handbollssviten** i Outfit. **Tröjbakgrunden (`bakgrund.jpg`) ligger kvar**, tonad med papper i ljust och med grafit i mörkt.
15. Numrerade kort utan ikoner och utan färgkodning, med en ojämn indelning (två stora kort överst, därefter tre i olika bredd, Matchanalys som en smal rad). **Ingen "Senast öppnad"-ruta.** Orange accent bara på en markerad ruta om det senare behövs, inte som färgkodning.
16. Klubbens **logga, namn och lagväljare** ligger centrerade ovanför "Välj app" (loggan stor, 120 px). Lagen visas som knappar med ålderskull (till exempel F2010 och F2014), det aktiva är markerat och ett klick byter. **"Redigera profil"** står som en liten länk under, så att bara den öppnar redigeringen och inte hela rutan.
    Startsidans kort för Tracker heter **Goalkeepertracker** (ett ord), som appen.
17. Material-listan under korten. **Införd 2026-12-03 i den nuvarande startsidan:** en linje under apparna och rubriken **Inlärningsmaterial** över en enkel lista utan ikoner med målvaktskompendiet, Grunder och skott och Korskörning. Matchanalys (utgråad) och Manualer ligger bredvid varandra på apparnas sista rad. Matchanalys är utgråad och märkt "Under utveckling" tills den är klar.
18. Mörkt och ljust läge.

## 2. Gemensam profil

Det här ersätter första versionen av förslaget i `CLAUDE.md` (en profil med ett lag).

**Modell: en profil per klubb, och klubben kan ha många lag.**

- **Klubb:** namn, logga och färg. Loggan förminskas till högst 256 px.
- **Lag:** varje lag hör till en klubb och har bara en **ålderskull** (till exempel F2010, F2014, P14). Inget lagnamn.
- **Aktivt lag:** profilen håller klubbens lag och ett aktivt lag. Det väljs på startsidan och styr vilket lags data alla appar visar.
- **Klubbnamn och logga följer profilen** (beslutat 2026-12-01). När en profil finns visar alla appar profilens klubbnamn och logga, och appens eget sparade namn och egen logga används inte för visning. Inget raderas och det som redan är sparat ändras inte bakåt (till exempel namnet på tidigare skrivna PDF:er och exporter). Saknas profilen används appens egna värden, som i dag.
- **Lagväljaren** finns på startsidan, inte i apparna. Apparnas namnskylt visar det aktiva laget (se punkt 12).
- **Startsidan** skapar, byter och redigerar klubben och lagen.
- **Apparna** läser profilen vid start. Finns den hoppar de över sin egen inloggnings- eller välkomstruta. Saknas den fungerar de som i dag, så att de förblir fristående.
- **Datan** ligger kvar i varje apps egen databas (`handball_gk`, `teambuilder`, `handball_playbook`, `match_summary`, och PracticePlanners `localStorage`). Bara profilen delas.
- **Lagring:** `localStorage`, nyckel `svit_session`, på samma adress som apparna. **Format v1 (infört på startsidan 2026-12-01):**

```json
{
  "version": 1,
  "klubb": { "id": "club_ab12cd34", "namn": "Exempel IF", "logga": "data:image/png;base64,..." },
  "lag": [
    { "id": "team_ef56gh78", "aldersgrupp": "P14" },
    { "id": "team_ij90kl12", "aldersgrupp": "P12" }
  ],
  "aktivtLagId": "team_ef56gh78"
}
```

  `logga` är valfri. Äldre profiler där lagen har ett `namn` läses fortfarande, fältet ignoreras. Loggan är en PNG förminskad till högst 256 px på längsta sidan. `aktivtLagId` pekar på ett av lagen, ett aktivt lag i taget, delat av alla appar. ID:n följer `suite-schema.md`: `team_` finns redan där, **`club_` är nytt** och måste läggas in i alla kopior av `suite-schema.md` när appar börjar läsa profilen.
- **Så läser en app profilen** (när den görs): `JSON.parse(localStorage.getItem('svit_session'))`. Finns den inte, eller saknar `klubb`, `lag` eller är trasig, fungerar appen som i dag. Appen ska aldrig skriva till nyckeln, bara startsidan ändrar profilen.
- **Integritet:** profilen innehåller **bara klubbnamn, logga och lagens ålderskull**. Aldrig något om spelare. Teambuilders bedömningar, PIN och spelarsamtal stannar i Teambuilder.
- **iPad:** inte en prioritet nu, appen används primärt på dator. Frågan om installerade appar med egen lagring får vänta.

**Per app, vad som behöver avgöras eller göras:**

| App | Idag | Vid införandet |
|---|---|---|
| Tracker | `clubs[]`, varje post har namn, logga och ålderskull och motsvarar i praktiken ett lag | Varje post kopplas till ett lag i profilen utan att något tappas. Lista med aktiva lag. |
| Teambuilder | En trupp med `squadName` och `logo` | **Behåller en trupp** (beslutat 2026-12-01). Truppen kopplas till ett lag. Profilen fyller i klubbnamn och logga, och `onboarded` blir sann när en profil finns. När ett annat lag är aktivt visar appen att truppen hör till det första laget och inte följer med. |
| Matchanalys | Har `lagId` och en sessionsmodul (`session.aktuelltLag()`) | Minsta ändringen: sessionsmodulen läser profilen. |
| PracticePlanner | Pass utan `lagId` | Befintliga pass kopplas till profilen första gången. Exporter märks med `lagId`, och äldre filer utan det måste fortfarande gå att läsa. |
| Playbook | Ingen profil | Visar logga i menyn och bredvid hamburgaren. Ingen data knyts till profilen. |

## 2b. Status

- **Införd:** profilrutan på startsidan (`index.html`). Första gången man öppnar startsidan utan profil visas rutan "Skapa klubbens profil": klubbnamn, valfri logga och ett eller flera lag (bara ålderskull, ett markerat som aktivt). **Senare** stänger rutan utan att skapa något, och den kommer inte tillbaka under samma webbläsarsession men visas igen nästa gång. Med en profil visas klubbens logga, namn och lagen som knappar centrerat ovanför "Välj app". Ett klick på en lagknapp byter aktivt lag direkt, och "Redigera profil" öppnar rutan för att ändra klubb, logga och lag.
- **Inte gjort:** ingen app läser profilen än, ingen koppling av befintlig data (se avsnitt 2c), ingen namnskylt och ingen ny design. Det kommer app för app.

## 2c. Koppla befintlig data (beslutat 2026-12-01)

Exempel som gäller nu: **Tracker har två lag (F2010 och F2014) och Teambuilder har en trupp (F2014).**

- Profilen skapas med lagen **F2010** och **F2014**, skrivna exakt som i apparna. Kopplingen matchar på ålderskullens text, så "F10" matchar inte "F2010" automatiskt.
- Datan flyttas aldrig. Varje app sparar lagets `team_`-id på sin egen data i ett nytt valfritt fält, och inget tas bort. Det är appen som kopplar, aldrig startsidan, och startsidan läser aldrig en apps databas.
- **Tracker:** varje klubbpost föreslås höra till lag med samma ålderskull, och användaren bekräftar. Oklart val betyder en synlig fråga, aldrig en tyst gissning.
- **Teambuilder:** en trupp, kopplad till F2014. För F2010 visas ingen trupp.
- **Nytt lag:** det som hör till ett lag börjar tomt i varje app när man byter till det (Tracker en ny post utan målvakter och matcher, Matchanalys utan rapporter, PracticePlanner utan pass, Teambuilder ingen trupp).
- **Backup först:** innan en app kopplar något ska den erbjuda att exportera en backup.
- Att bestämma senare: om PracticePlanners egna övningar och Playbooks mönsterbank är gemensamma för klubben (förslag) eller per lag.

## 2d. Nästa steg: koppla PracticePlanner och Teambuilder (planerat, inte påbörjat)

Tillagt 2026-12-03. Tiden finns inte just nu, så det här är en plan att ta upp senare. Båda repona var rena och uppdaterade vid planeringen (PracticePlanner v1.6, Teambuilder v20).

**Varför de två först:** de hänger ihop genom träningsgrupperna. Teambuilders gruppexport (`handbollssviten/groups@1`) har ett fält `teamId` som idag alltid är `null` (`src/app.js`, vid raden som bygger `groups`), och PracticePlanner läser det vid import. Kopplas båda till profilen kan en grupp följa med till rätt lag.

**Ordning för kopplingen i alla appar:** PracticePlanner och Teambuilder först, därefter Matchanalys (minsta ändringen, har redan `lagId`), Playbook, och Tracker sist.

**Gemensamt:**
- Apparna läser `svit_session` och skriver aldrig till den. Bara startsidan ändrar profilen. Finns ingen profil fungerar appen som idag.
- Befintlig data får ett **nytt valfritt fält** med lagets `team_`-id. Inget tas bort och inget flyttas.
- **Backup först:** innan en app kopplar något erbjuder den att exportera en backup.
- En liten markering i menyn visar kopplingen: logga, klubbnamn och aktivt lag. Resten av designen rörs inte i det steget.
- Oklart val är alltid en synlig fråga, aldrig en tyst gissning.

**PracticePlanner (v1.6 → v1.7):**
- Befintliga pass och säsonger saknar lag. Första gången en profil finns frågar appen "Vilket lag hör de till?", med det aktiva laget förvalt.
- Pass och säsonger visas för aktivt lag, och nya får det lagets id.
- Egna övningar är gemensamma för klubben. Träningsgrupper från Teambuilder följer sitt `teamId`.
- Exporten märks med lagets id, och äldre filer utan det ska fortfarande kunna läsas. Hur en fil med ett annat lag än det aktiva ska behandlas vid import är inte bestämt.

**Teambuilder (v20 → v21):**
- Truppen kopplas till ett lag (exemplet F2014), som en fråga första gången.
- Välkomstrutan hoppas över på en tom enhet när en profil finns. Klubbnamn och logga kommer från profilen.
- Gruppexporten får `teamId` satt till lagets id.
- **Beslutat 2026-12-03: blockera.** När aktivt lag inte är truppens lag (till exempel F2010 aktivt men truppen är F2014) visar Teambuilder en sida som säger att truppen hör till F2014 och länkar till startsidan för att byta lag. Datan rörs inte, och inget i appen går att använda för fel lag. En banderoll som låter en jobba vidare valdes bort, eftersom det kan göra att spelare läggs in i fel lag.
- Kräver `CHANGELOG`, ett omskrivet avsnitt i `docs/handbok.html` med ny PDF (`node docs/make_pdf.js v21`), en ny testsvit och att de befintliga går gröna. Det är en genererad fil: ändra i `src/` och bygg om. Ingen `DATA_VERSION`-höjning behövs (valfritt fält), men det ska kontrolleras mot `normalizeRoot`.

**`suite-schema.md`** ska få de nya valfria fälten (`lagId` på pass och säsonger, `teamId` i gruppexporten) i **alla sex kopior** samtidigt.

**Tid:** ungefär 3–5 timmar för de två apparna tillsammans, inklusive tester, handbok och schema. Varje push kräver ett ja.

## 2e. Teambuilder: gradering och algoritm (beslut och att göra)

Tillagt 2026-12-03. **Inget är ändrat i Teambuilder.** Det här är beslut och en planerad liten ändring, plus en förklaring av hur indelningen fungerar så att den finns kvar.

### Beslut om graderingsskalan

- **Graderingen behåller skalan 1–10.** Försvaret behåller 1–5.
- **Finare steg (till exempel halva poäng) avvisades.** Algoritmen räknar på gruppernas snitt, och snittet av sex eller sju spelare blir ändå ett decimaltal, så finare steg på varje spelare ger nästan ingen jämnare indelning. En tränares bedömning är sällan säkrare än ett eller två steg, så halva poäng ger en falsk känsla av precision och tar längre tid att sätta. Handboken säger redan att det är skillnaden mellan en 3:a och en 8:a som gör lagen jämna, inte skillnaden mellan 6 och 7.
- **Att gå tillbaka till 1–5 avvisades.** Appen hade 1–5 en gång och gick medvetet till 1–10 (`DATA_VERSION` 2, gamla värden fördubblades i `normalizeRoot`). Att gå tillbaka betyder att runda ihop värden, och det går inte att ångra, vilket bryter mot regeln att en migrering aldrig får tappa något en användare har lagt in. Med fem steg blir dessutom fler spelare lika, och balansindikatorns gräns (OK vid högst 1,0) måste göras om.

### Att göra: ankartexter under graderingsknapparna

Om svårigheten är att välja mellan tio steg ska valet göras enklare utan att siffrorna ändras. **Förslag:** en liten text under knapparna med ankarpunkter, till exempel "1–3 behöver mest stöd, 4–7 mitten, 8–10 starkast". Formuleringen är inte bestämd.

- Gäller graderingen i spelardialogen (under **Bedömning**) och i fliken **Nivåer** (`lvlpick` och `lvlrow2` i `src/app.js`). Försvarets 1–5 kan få motsvarande text om det behövs.
- Rör ingen data och inget i algoritmen. Ingen `DATA_VERSION`-höjning.
- Texten får aldrig visas utanför PIN-skyddet, eftersom bedömningarna aldrig får synas i resultat, utskrifter eller exporter.
- Kräver ny version (2.1), post i `CHANGELOG.md`, ett omskrivet stycke i handboken (avsnitt 5, "Bedömningar bakom PIN") med ny PDF, och att testsviterna går gröna.
- Tid: ungefär 1 timme.

### Så delar algoritmen in lag (referens, `computeDivision` i `src/app.js`)

Fyra steg:
1. Låsta spelare (par och trior) slås ihop till enheter som alltid hamnar i samma grupp.
2. Målvakterna läggs först, en per grupp så länge de räcker (grupper med färre målvakter först, därefter starkast först). Det enda undantaget är låsta målvaktspar.
3. Resten delas ut som en orm (bäst, näst bäst, och tillbaka åt andra hållet) med en kapacitetsgräns per grupp. Är "jämna nivåer" av delas spelarna ut slumpmässigt.
4. Upp till **4 000 slumpade byten** av två spelare mellan två grupper. Ett byte behålls om poängsumman sjunker (eller är lika, med 25 % chans), annars ångras det. Resultatet kan därför skilja lite varje gång, och **Dela om** ger en ny variant.

Poängsumman (lägre är bättre):

| Vad | Straff eller bonus |
|---|---|
| Ett låst par som hamnar isär | 1 000 000 |
| En grupp utan målvakt (när målvakter finns att fördela) | 20 000 per grupp |
| Ojämn nivå | 800 × (gruppens snitt − totalsnittet) i kvadrat, summerat |
| Ojämnt försvar | samma som nivån, på skalan 1–5 |
| För många på samma position | 250 per spelare över "rättvist antal" (`ceil(totalt / antal grupper)`) |
| Ojämnt antal vänsterhänta | 180 per spelare från lika fördelning |
| "Bra tillsammans"-par i samma grupp | −150 |
| "Sprid"-par i samma grupp | +400 |
| Spelade ihop senast (om "variera" är på) | 60 per par |

Gränsvärden och skalor:
- **Gradering** 1–10, utan värde räknas **5,5**. **Försvar** 1–5, utan värde räknas **3**.
- **Antal grupper:** minst 2. Knapparna är 2, 3 och 4, "Eget" tillåter 2–12, "Grupper om …" räknar antalet ur önskad storlek. Cuper: 2–8 lag.
- **Gruppstorlek:** n spelare på T grupper ger `n/T` avrundat nedåt eller en spelare till (utom när låsta grupper tvingar annat).
- **Balansindikatorn** (kräver PIN) visar OK vid skillnad mellan högsta och lägsta gruppsnitt på **högst 1,0** (nivå) och **högst 0,5** (försvar).
- **Förvalda parametrar:** nivå, målvakt, position, relationer och försvar på. Vänsterhänta och "variera mot förra gången" av.

Det mesta av detta står redan i handboken. Förklaringen här är en kompakt version med själva siffrorna, som handboken inte har.

## 2f. Master-backup för hela sviten (planerat, inte påbörjat)

Tillagt 2026-12-03. **Inget är byggt.** Idén: en knapp på startsidan som sparar hela sviten i en fil, och senare läser in den igen, så att man slipper exportera i varje app för sig.

### Hur det skulle fungera

- Alla appar ligger på samma adress (`trenchrox.github.io`). Startsidan öppnar varje app i en **dold ram** och ber den exportera eller importera via `postMessage`. Det är samma teknik som Playbook och PracticePlanner redan använder för planbilderna (se Playbooks `CLAUDE.md`, "Inbäddat läge"), så mönstret finns.
- Varje app får en liten hanterare som anropar sin **befintliga** export och import. Då ändras inga datamodeller, och varje app läser själv in sin del med sin egen kontroll och migrering. Startsidan skriver aldrig rakt in i en apps databas.
- Startsidan lägger ihop delarna i en fil, till exempel `handbollssviten-masterbackup-ÅÅÅÅ-MM-DD.json`, med profilen (`svit_session`) och en del per app. Varje del är appens egen backupfil, oförändrad.
- Det fungerar bara från en webbadress, inte från en lokal fil (`file://`).

### Faser

1. **Spara allt (export).** Säkert och ger mest skydd mot förlorad data. Ungefär 4–5 timmar.
2. **Läs in allt (import)**, med en förhandsvisning per app innan något skrivs över, som visar om appen ersätter eller slår ihop. Ungefär 4–6 timmar extra. Kommer först när exporten fungerar.

Totalt ungefär 8–12 timmar, inklusive tester, versioner, manualer och push i sex repon. Varje app får en liten hanterare (ungefär en halvtimme till en timme per app).

### Att kontrollera innan det byggs

- **PracticePlanners export tar inte med säsongerna** (se dess `CLAUDE.md`: "Teman och säsongsdata följer inte med"). Antingen utökas exporten, eller så läser hanteraren hela `S` ur `localStorage`, vilket är enkelt eftersom allt ligger under en nyckel.
- **Matchanalys** exporterar per lag, så den delen behöver några extra tankar.
- **Exakt vad Teambuilders och Playbooks backuper innehåller** har inte kontrollerats. Det ska stämmas av mot varje apps import.
- **Teambuilders integritetsregel:** att läsa in en backup får aldrig ge fler rättigheter än appen ger idag, till exempel att sätta bedömningar utan PIN.

### Integritet

En enda fil med hela sviten innehåller allt: spelarnamn, bedömningar och PIN-hashen i Teambuilder, och matchdata i Tracker. Den blir känsligare än varje app för sig.

- **Öppen fråga:** ska filen kunna krypteras med ett lösenord i webbläsaren (utan server, med Web Crypto), eller räcker en tydlig varning vid nedladdning? **Förslag:** valfritt lösenord plus varning. Det kostar några timmar extra.
- Filen får aldrig läggas i något publikt repo, och aldrig något med barn i sviterepot (se `Filma övningar` i `CLAUDE.md` för samma regel).

### Övrigt att tänka på

- **Storlek:** loggor och bilder i Tracker kan göra filen stor, kanske flera MB.
- **Läs in betyder ersätta eller slå ihop.** Apparna gör olika idag, så förhandsvisningen måste säga vilket.
- **Påminnelse:** startsidan kan visa "senaste master-backup för X dagar sedan" (sparas i `localStorage`), som Matchanalys redan gör för sin egen backup.
- **Profilen** (`svit_session`) följer med i filen. Vid en tom enhet kan den återställas därifrån.

## 2g. Länka ID:n mellan apparna, inklusive Videoanalys (planerat, beslutat 2026-12-03)

När ID:n och spelare länkas mellan apparna (se 2d och `suite-schema.md`) tar vi också med **Trackers lagbank-ID** till Videoanalys, så att motståndaren i en match pekar på ett lag i lagbanken i stället för att vara fritext.

- Videoanalys läser då bara lagets `id` och `name` (aldrig spelare eller scoutinganteckningar, som kan gälla barn), på användarens kommando och bara aktiv klubbs lagbank.
- Namnet kopieras in i matchen så att historiken består om lagbanken ändras. Fritext finns kvar som reserv.
- Videoanalys regel "läser aldrig `handball_gk`" (deras `CLAUDE.md`) ändras då, och fältlistan i deras `INTEGRATION.md` med den.
- **Tills dess (Videoanalys 1.12):** eget lag hämtas ur profilen (`svit_session`, klubbnamn och aktivt lags ålderskull), matchen har Hemma/Borta, och motståndaren skrivs in som text.

## 2h. Idé: följa en spelare i Videoanalys (parkerad 2026-12-05, inte planerad)

Verktyget **Följ** byggdes i Videoanalys 1.22–1.23 och togs bort ur verktygsraden i 1.24 efter första provet. Det här är vad som lärdes, så att det kan tas upp igen.

- **Vad det var:** man drog en ruta runt en spelare på en pausad bildruta, och ringen följde spelaren framåt några sekunder. Ren bildmatchning i webbläsaren (480 px-kopia, kamerans panorering inräknad), ingen modell, inget beroende. Spåret sparades som `follow` med `track` i ritningen.
- **Vad som provades:** på ett 10 s-klipp med panorerande kamera höll spåret 5–8 s. På iPad tappade det spelaren efter 1,5 s i ett klipp med mörk tröja mot gräs och en för stor ruta. Det räckte inte för att vara användbart i vardagen.
- **Känt svagt:** snabba kamerasvep och zoom, skymda spelare, och spelare i samma tröja som korsar varandra (spåret kan hoppa över till fel spelare utan att märka det). Spår längre än ett par sekunder kräver att tränaren kontrollerar och rättar.
- **Om det tas upp igen:**
  - Börja med riktiga klipp från iPad (utan att de hamnar i något repo, de visar barn) och mät hur länge spåret håller innan något byggs.
  - Möjliga steg: en bättre mall (flera mallar per spelare, färghistogram), rättning direkt på bildrutan (flytta ringen och fortsätt därifrån), eller en riktig personmodell som laddas ned en gång och cachas (som språkmodellen i Matchanalys). En modell ändrar beräkningen av vad appen väger: filstorlek, prestanda på iPad och integritet.
  - Följa en spelare genom en hel match, eller mäta löpsträckor och positioner på planen, är något helt annat och mycket större (kamerakalibrering mot planlinjer behövs).
- **Integritet:** spårdata ska stanna lokalt och kopplas till ritningen, aldrig till namn eller bild på barn.
- **Koden:** finns kvar i Videoanalys (`videoanalys.html`, `trkStart`/`trkStep`, `followRun`) men verktyget är dolt. Äldre ritningar med spår visas som förut.

## 3. Öppna frågor

1. ~~Konflikter vid första mötet~~ **Avgjort 2026-12-01:** klubbnamn och logga följer alltid profilen. Kvar att bestämma är hur en app som redan har ett eget namn (till exempel Trackers "Exempel IF P14") får sin ålderskull: ska den hämtas ur namnet eller väljas i lagväljaren första gången?
2. **Hur Trackers poster blir lag.** Ska varje `clubs[]`-post bli ett lag i profilen, och hur väljs klubben när posterna har olika namn?
3. ~~Profilens exakta format~~ **Avgjort:** format v1 ovan.
4. ~~Gäller lagvalet i alla appar eller per app?~~ **Avgjort 2026-12-01:** lagvalet görs på startsidan och gäller alla appar.

## 4. Tidsuppskattning

Grova uppskattningar av arbetet, inte kalendertid. Varje push kräver ett ja. Jag har inte mätt tiderna per app, förutom Outfit-testet, så de kan skilja åt.

| Del | Uppskattning |
|---|---|
| Startsidan: ny design, märke och klubb- och lagmeny | 1–2 timmar |
| Typsnitt, färger, accent och inga effekter, per app (Tracker 1–1,5, Teambuilder 1, Playbook 1, PracticePlanner 0,75, Matchanalys 1) | 5–6 timmar |
| **Ljust läge i Matchanalys** (ny) | 1–1,5 timmar |
| Neon i Tracker (heatmap, staplar, PDF) | ca 1 timme |
| Namnskylt med logga i alla appar, plus märket i Playbook | 2–3 timmar |
| Profilen med klubb och flera lag: Tracker 2–3, Teambuilder 1,5–2, PracticePlanner 1–2, Matchanalys 1, Playbook 0–0,5. Skapa, byta och redigera klubb och lag på startsidan 2–3 | 8–11 timmar |
| Manualer, CLAUDE.md, versioner, tester och pushar | 2–3 timmar |
| **Totalt** | **ungefär 20–28 timmar** |

Mest osäkert är profilen: Trackers poster, att befintlig data ska tas över, och att Teambuilders testsviter måste fortsätta gå gröna.

**Förslag på ordning:** utseendet först, per app (ingen data berörs). Därefter profilen: PracticePlanner och Teambuilder först (se avsnitt 2d), sedan Matchanalys, Playbook, och Tracker sist. Beslutet är att utseendet och profilen införs samtidigt, så ordningen kan justeras.

## 5. Vid införandet

- **Versioner:** alla appar och startsidan har sedan 2026-12-03 samma versionsregler och började på 2.0 (se `Versionering` i `CLAUDE.md`). När designen och profilen införs räknas första siffran upp (3.0) om det räknas som ett stort steg, annars andra siffran.
- **Manualerna** behöver nya skärmbilder: Tracker, PracticePlanner, Matchanalys, Playbook och Teambuilder. De byggs om (se `Manualer` i `CLAUDE.md`).
- **Teambuilder och Matchanalys** är genererade filer. Ändra i källfilerna (`src/`) och bygg om, redigera aldrig de byggda filerna.
- **Typsnittsfilerna** bäddas in som woff2 (latin-delmängd, ca 14 kB per vikt), eftersom apparna ska fungera utan nätet.
- Kör Teambuilders testsviter före en push.

## 6. Värden att återskapa

Färgerna är de som användes i mockuparna.

**Ljust läge (papper):** bakgrund `#f1eee4`, kort `#faf8f1`, nästlade ytor `#ebe7db`, `#e0dccf`, sidomeny `#f6f3ea`, text `#12161b`, dämpad text `#5f635f`, linjer `rgba(18,22,27,0.11)`.

**Mörkt läge (grafit):** bakgrund `#232427`, kort `#2d2e32`, nästlade ytor `#38393e`, `#44454b`, sidomeny `#1e1f22`, linjer `rgba(255,255,255,0.10)`, dämpad text `#a4a5ab`.

**Accent (bärnsten):** `#fcab00` som fyllning och i mörkt läge. Text och markeringar i ljust läge: `#a86f00` (bärnsten på papper har bara kontrast 1,6, den mörkare nyansen 3,7). Text på bärnstensfylld yta: `#1f2505`.

**Paletten som accenten kommer ur** (uppskattad ur bild): mörk oliv `#333d09`, grön `#4f7d22`, gul `#fbd85d`, bärnsten `#fcad00`, blålila `#9fb1db`.

**Neonskalan** (rött vid 0 %, gult vid 50 %, grönt vid 100 %):

```js
function neonRGB(pct){
  const t = Math.max(0, Math.min(1, pct / 100));
  const A = [255,36,92], M = [255,238,0], G = [40,255,90];
  const mix = (a,b,u) => a.map((v,i) => Math.round(v + (b[i]-v)*u));
  return (t < .5 ? mix(A,M,t*2) : mix(M,G,(t-.5)*2)).join(',');
}
// bakgrund: `rgb(${neonRGB(pct)})`, text #0a0a0a
```

**Inga effekter:** `box-shadow`, `text-shadow`, `backdrop-filter` och toningar tas bort i alla appar, och `--shadow` sätts till `none`.

**Typsnitt:** Outfit 600 (`@fontsource/outfit`, latin). Hämtat från Google Fonts-paketet, öppen licens. Outfit gjordes ungefär 18 % mindre än Big Shoulders i testet (`size-adjust: 82%`), och rubrikstorlekarna kan finjusteras per ställe.

**Vad testades:** startsidan, PracticePlanners översikt och planering, Trackers målvaktsvy och matchvy, Teambuilders trupp och träning, Playbooks rityta och Matchanalys start och inställningar. Teambuilders spelarsamtal och cup, Playbooks mönsterbank, Matchanalys granskning och hur det ser ut på stående iPad provades inte.
