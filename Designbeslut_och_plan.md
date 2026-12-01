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
12. **Ålderskull under skylten:** under klubbens logga och appens namn finns en väljare för ålderskull (lag, till exempel P12 eller P14), som listar klubbens lag ur profilen. Valet byter vilket lag appen visar.
13. **Klubbnamn och logga följer alltid profilen** i alla appar (se avsnitt 2).

### Startsidan

14. Rubriken **Handbollssviten** i Outfit. **Tröjbakgrunden (`bakgrund.jpg`) ligger kvar**, tonad med papper i ljust och med grafit i mörkt.
15. Numrerade kort utan ikoner och utan färgkodning, med en ojämn indelning (två stora kort överst, därefter tre i olika bredd, Matchanalys som en smal rad). **Ingen "Senast öppnad"-ruta.** Orange accent bara på en markerad ruta om det senare behövs, inte som färgkodning.
16. Klubbens märke och namn **uppe till vänster**, klickbart, med en meny för att byta klubb och lag. "Säsong 2026/27" som liten etikett uppe till höger.
    Startsidans kort för Tracker heter **Goalkeepertracker** (ett ord), som appen.
17. Material-listan under korten. Matchanalys är utgråad och märkt "Under utveckling" tills den är klar.
18. Mörkt och ljust läge.

## 2. Gemensam profil

Det här ersätter första versionen av förslaget i `CLAUDE.md` (en profil med ett lag).

**Modell: en profil per klubb, och klubben kan ha många lag.**

- **Klubb:** namn, logga och färg. Loggan förminskas till högst 256 px.
- **Lag:** varje lag hör till en klubb och har namn och ålderskull (till exempel P12, P14).
- **Aktiva lag:** profilen håller en lista med klubbens lag och vilka som är aktiva. Det aktiva laget (eller lagen) styr vilket lag apparna visar. Det här gäller **alla apparna**, inte bara Tracker.
- **Klubbnamn och logga följer profilen** (beslutat 2026-12-01). När en profil finns visar alla appar profilens klubbnamn och logga, och appens eget sparade namn och egen logga används inte för visning. Inget raderas och det som redan är sparat ändras inte bakåt (till exempel namnet på tidigare skrivna PDF:er och exporter). Saknas profilen används appens egna värden, som i dag.
- **Lagväljaren:** ålderskullen väljs i namnskylten i varje app, bland klubbens lag i profilen.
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
    { "id": "team_ij90kl12", "aldersgrupp": "P12", "namn": "Röda" }
  ],
  "aktivtLagId": "team_ef56gh78"
}
```

  `logga` och lagets `namn` är valfria. Loggan är en PNG förminskad till högst 256 px på längsta sidan. `aktivtLagId` pekar på ett av lagen, ett aktivt lag i taget (öppen fråga 4 gäller om det ska delas av alla appar). ID:n följer `suite-schema.md`: `team_` finns redan där, **`club_` är nytt** och måste läggas in i alla kopior av `suite-schema.md` när appar börjar läsa profilen.
- **Så läser en app profilen** (när den görs): `JSON.parse(localStorage.getItem('svit_session'))`. Finns den inte, eller saknar `klubb`, `lag` eller är trasig, fungerar appen som i dag. Appen ska aldrig skriva till nyckeln, bara startsidan ändrar profilen.
- **Integritet:** profilen innehåller **bara klubbnamn, logga, färg, lagnamn och ålderskull**. Aldrig något om spelare. Teambuilders bedömningar, PIN och spelarsamtal stannar i Teambuilder.
- **iPad:** inte en prioritet nu, appen används primärt på dator. Frågan om installerade appar med egen lagring får vänta.

**Per app, vad som behöver avgöras eller göras:**

| App | Idag | Vid införandet |
|---|---|---|
| Tracker | `clubs[]`, varje post har namn, logga och ålderskull och motsvarar i praktiken ett lag | Varje post kopplas till ett lag i profilen utan att något tappas. Lista med aktiva lag. |
| Teambuilder | En trupp med `squadName` och `logo` | Profilen fyller i dem. `onboarded` blir sann när en profil finns. |
| Matchanalys | Har `lagId` och en sessionsmodul (`session.aktuelltLag()`) | Minsta ändringen: sessionsmodulen läser profilen. |
| PracticePlanner | Pass utan `lagId` | Befintliga pass kopplas till profilen första gången. Exporter märks med `lagId`, och äldre filer utan det måste fortfarande gå att läsa. |
| Playbook | Ingen profil | Visar logga i menyn och bredvid hamburgaren. Ingen data knyts till profilen. |

## 2b. Status

- **Införd:** profilrutan på startsidan (`index.html`). Första gången man öppnar startsidan utan profil visas rutan "Skapa klubbens profil": klubbnamn, valfri logga och ett eller flera lag (ålderskull och valfritt namn, ett markerat som aktivt). **Senare** stänger rutan utan att skapa något, och den kommer inte tillbaka under samma webbläsarsession men visas igen nästa gång. Med en profil visas ett litet märke centrerat ovanför "Välj app": loggan ligger **stor (120 px hög) ovanför klubbnamnet**, och under namnet står aktivt lag. Utan logga visas initialerna i en ruta på 104 px. Klick på märket öppnar profilen för att ändra klubb, logga och lag eller byta aktivt lag.
- **Inte gjort:** ingen app läser profilen än, ingen namnskylt, ingen lagväljare i apparna och ingen ny design. Det kommer app för app.

## 3. Öppna frågor

1. ~~Konflikter vid första mötet~~ **Avgjort 2026-12-01:** klubbnamn och logga följer alltid profilen. Kvar att bestämma är hur en app som redan har ett eget namn (till exempel Trackers "Exempel IF P14") får sin ålderskull: ska den hämtas ur namnet eller väljas i lagväljaren första gången?
2. **Hur Trackers poster blir lag.** Ska varje `clubs[]`-post bli ett lag i profilen, och hur väljs klubben när posterna har olika namn?
3. ~~Profilens exakta format~~ **Avgjort:** format v1 ovan.
4. **Gäller lagvalet i alla appar eller per app?** Förslag: ett aktivt lag i taget som delas av alla appar, så att ett byte i en app slår igenom i de andra. Alternativt väljer varje app sitt eget lag.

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

**Förslag på ordning:** utseendet först, per app (ingen data berörs). Därefter profilen: Matchanalys och PracticePlanner först, Teambuilder, Playbook, och Tracker sist. Beslutet är att utseendet och profilen införs samtidigt, så ordningen kan justeras.

## 5. Vid införandet

- **Versioner:** varje app höjer versionen enligt sina egna regler. Teambuilder räknar hela steg, de andra andra siffran.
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
