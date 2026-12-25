# Handbollssviten

Repot för allt som gäller sviten som helhet: det som är gemensamt för Tracker, Teambuilder och Playbook, och arbetet med att slå ihop dem till en app.

Varje app bor kvar i sitt eget repo och har sin egen CLAUDE.md. Det som bara gäller en app hör hemma där, inte här.

| App | Repo |
| --- | --- |
| Tracker (målvakt) | `trenchrox/handball_g_trk` |
| Teambuilder | `trenchrox/teambuilder-handboll` |
| Playbook | `trenchrox/playbook-handboll` |

Detaljerna om varje apps inloggning och lagring står under "Inloggning" i respektive repos CLAUDE.md. Jämförelsen nedan bygger på dem.

## Versionering (gemensam för hela sviten)

**Från 2.0, 2026-12-03 har alla appar och startsidan samma versionsregler och började på 2.0.** Därefter räknar varje app sin egen version, så numren glider isär.

- **Andra siffran höjs** vid nya funktioner och fixar (2.0 → 2.1).
- **Första siffran höjs** vid stora steg, och **alltid** när sparad data behöver skrivas om. Då krävs en migrering som aldrig tappar något en användare har lagt in.
- **Höj versionen vid varje ändring av en appfil.** Den styr service workerns cache (där det finns en) och visas i appens meny.
- Äldre nummer i texter och commits (Tracker 2.x, Teambuilder v1–v20 i hela steg, övriga 1.x) avser tiden före omräkningen. Nummer och cachenamn jämförs aldrig som tal, bara som namn, så att gå från 2.12 till 2.0 är ofarligt.

| Del | Version | Var den står |
|---|---|---|
| Startsidan | 2.9 | `index.html`, `APP_VERSION` (visas längst ner) |
| Tracker | 2.12 | `handball_g_trk_ipad.html`, `APP_VERSION` |
| Teambuilder | 2.24 | `src/app.js`, `APP_VERSION` (bygg om). Datans version är `DATA_VERSION`, en annan sak |
| Playbook | 2.7 | `playbook.html`, `APP_VERSION` |
| PracticePlanner | 2.9 | `practiceplanner.html`, `APP_VERSION` |
| Matchanalys | 2.9 | `data/modell.js` (`VERSION.app`) och `sw.js` (`APP_VERSION`), bygget kontrollerar att de är lika. Datamodellens version (`VERSION.datamodell`) är ett eget heltal och inte längre kopplad till appens första siffra |
| Videoanalys | 1.28 | `videoanalys.html`, `APP_VERSION` i `trenchrox/videoanalys`. Har inte räknats om till 2.x |

**Senaste backup (infört 2026-12-22).** Varje verktyg skriver en tidsstämpel (millisekunder som text) i `localStorage` när en backup laddas ner, och visar "Senaste backup: datum" vid sin backupknapp. Startsidan läser nycklarna och visar raden på varje kort. Nycklarna: `handball_gk.backup` (Tracker), `teambuilder.backup`, `handball_playbook.backup`, `handbollssviten.practiceplanner.backup`, `match_summary.backup` och `videoanalys.backup`. Inget annat än tiden sparas där, och startsidan skriver aldrig till dem.

Manualerna anger vilken version de hör till. Byggs en ny version ska manualens versionstext följa med.

## LUGI:s designmall: ändras inte

`malvaktskompendium_html_v1.html` är LUGI:s designmall och ändras aldrig i utseende, typsnitt eller layout. Det gäller också sidorna som är byggda i samma utseende: `utespelare.html` (Grunder och skott) och `korskorning.html`. Typsnitten där är Roboto Slab och Open Sans, och de ska vara kvar. Ändra bara innehåll när användaren ber om det.

Typsnittsbyten (till exempel nya rubriktypsnitt) gäller bara apparna och startsidan, inte kompendiet och dess systersidor.

## Jämförelse mellan apparna: inloggning och lagring

| | Tracker | Teambuilder | Playbook |
| --- | --- | --- | --- |
| Inloggning | Profil (lagnamn) | Välkomstruta (valfria fält) | Ingen |
| Konto/server | Nej | Nej | Nej |
| IndexedDB-namn | `handball_gk` | `teambuilder` | `handball_playbook` |
| Store / nyckel | `kv` / `root` | `kv` / `root` | `kv` / `root` |
| localStorage | Bara `handball_gk_v3` (legacy, läses/rensas) | Används inte | Används inte |
| Datamodell | `{clubs[], activeClubId, theme}`, flera lag | En trupp, enda root | En bank, enda root |
| Utloggning | Finns inte (bara "Nollställ allt") | Finns inte ("Lås" gäller bara PIN) | Finns inte |
| Service worker-cache | `handboll-tracker-v1` | Ingen SW | `handboll-playbook-v1` |

**Lika:** allt lokalt, ingen server. Samma IndexedDB-mönster (`idbOpen/idbGet/idbSet/idbClear`, store `kv`, nyckel `root`, version 1). Inget riktigt konto: den som har enheten har datan. Backup som JSON-export/import. Nollställ allt = `idbClear()`.

**Skiljer:** bara Tracker har en profil som måste skapas före appen kan användas, och bara den hanterar flera lag. Teambuilder har valfri välkomstruta och en PIN som låser delar av appen, inte appen. Playbook har inget alls. Teambuilder saknar service worker och manifest.

**Skulle krocka på samma webbadress med delad lagring:**
- Samma origin delar IndexedDB och localStorage. De tre databasnamnen är olika, så IndexedDB-datan krockar *inte* idag. Det gäller bara så länge nya namn inte återanvänds.
- `idbOpen` anropar `indexedDB.open(NAMN, 1)` med version 1 och skapar store `kv` i `onupgradeneeded`. Läggs en app till som öppnar en befintlig databas med högre version, eller byter store-namn, går det inte att öppna den på ett säkert sätt.
- localStorage: bara Tracker använder `handball_gk_v3`. Nyckeln är unik idag, men det finns inget prefix som skyddar nya nycklar.
- Service workers: `sw.js` i samma mapp/scope registreras av flera sidor. En `sw.js` per app på samma origin och scope ersätter den andra. Cache-namnen är olika (`handboll-tracker-v1`, `handboll-playbook-v1`), men `activate` i varje SW raderar **alla** cachar som inte har dess eget namn, så den ena appens SW tömmer den andras cache.
- `manifest.json` har `start_url` per app. Två manifest på samma origin kan inte bägge vara "appen" för installation.
- "Nollställ allt" rensar bara appens egen databas, men Trackers rensar även localStorage-nyckeln. En gemensam sviteinloggning måste bestämma vad utloggning betyder, eftersom ingen app har något utloggningsbegrepp idag.
- Profil: Trackers `clubs` är en egen lagmodell. Teambuilders `squadName`/`logo` och Trackers klubbnamn/logga är separata kopior av samma sak, utan koppling.
- Onboarding: Trackers `#login` täcker hela skärmen tills profil finns. Teambuilders `#welcome` visas om `root.onboarded` är falsk. Delar apparna ett skal måste en gemensam ingång avgöra vilken som gäller.

## Förslag: gemensam profil (delvis beslutat)

Status: **delvis beslutat 2026-12-01**, se `Designbeslut_och_plan.md`. Det som gäller nu: en profil per klubb, klubben kan ha många lag, listan med aktiva lag gäller alla appar, och temat (mörkt och ljust) följer apparna. Förslaget nedan är den första versionen (ett lag, `lagId`) och är delvis ersatt: läs `Designbeslut_och_plan.md` först. **Startsidan skapar profilen sedan 2026-12-01** (format v1, nyckeln `svit_session`, se `Designbeslut_och_plan.md`). Ingen app läser den än, och inget i apparna ska ändras förrän beslutet införs.

### Mål
Man skapar eller väljer sitt lag en gång, på startsidan, och apparna använder det i stället för att var och en frågar efter lagnamn och logga. Det är ingen riktig inloggning: ingen kontrollerar vem man är.

### Vad förslaget är, och vad det inte är
- **Är:** en profil som sparas lokalt på enheten och läses av apparna. Inget konto, ingen server, ingen molnsynk.
- **Är inte:** konton med lösenord. De kräver en server eller extern tjänst (GitHub Pages kan inte kontrollera lösenord) och bryter mot principen "ingen server, inget konto". Teambuilder kallar den principen icke förhandlingsbar, eftersom appen hanterar uppgifter om barn. Konton är ett eget beslut och en betydligt större ändring.

### Hur det skulle fungera
Alla appar ligger på samma origin (`trenchrox.github.io`) och delar därför `localStorage`. Matchanalysen har redan förberett detta: den hämtar laget via `session.aktuelltLag()` och nämner nyckeln `svit_session`.

- **Nyckel:** `svit_session` i `localStorage`. Övriga nycklar ska fortsätta ha appens eget prefix (Matchanalys använder `match_summary.`).
- **Innehåll (förslag):** `{ version, lagId, namn, logga?, farg?, aldersgrupp? }`. `lagId` slumpas en gång. `logga` är en bild förminskad till högst 256 px, som i Tracker och Matchanalys.
- **Startsidan** skapar, byter och redigerar profilen.
- **Varje app** läser `svit_session` vid start. Finns profilen hoppar appen över sin egen inloggnings- eller välkomstruta och använder profilen. Saknas den fungerar appen som i dag, så att den förblir fristående.
- **Datan** ligger kvar i varje apps egen databas (`handball_gk`, `teambuilder`, `handball_playbook`, `match_summary`). Bara profilen delas.

### Vad varje app måste avgöra
- **Tracker:** har flera lag (`clubs[]`). En profil motsvarar ett lag. Behöver kopplas till ett befintligt lag, till exempel med ett fält som håller `lagId`, utan att något tappas.
- **Teambuilder:** har en trupp med `squadName` och `logo` men inget id. Profilen skulle fylla i dessa. `onboarded` ska bli sann när en profil finns.
- **Matchanalys:** har redan `lagId` och sessionsmodulen. Det är den minsta ändringen.
- **Playbook:** har ingen profil i dag. Ingen ändring behövs om man inte vill visa lagnamn och logga.

### Frågor som måste besvaras innan något byggs
1. **Installerade appar på iPad.** På en iPad kan varje app som läggs på hemskärmen få egen lagring, skild från Safari och från de andra apparna. Då syns inte en profil som skapats på startsidan i en installerad app. **Detta måste provas på en riktig iPad först.** Det avgör om förslaget räcker eller om profilen i stället måste föras över på annat sätt (till exempel en fil eller en länk).
2. **Befintlig data.** Vad händer med lag som redan finns på användarnas enheter? Kopplingen får aldrig tappa eller skriva över data.
3. **Flera lag.** Ska profilen vara ett lag eller en lista med ett aktivt lag, som Tracker har i dag?
4. **Rensad lagring.** Safari kan rensa lagring för sidor som inte används. Profilen ska gå att återskapa, till exempel via en backupfil.
5. **Backup.** Matchanalysens exporter är märkta med `lagId` och import till fel lag stoppas. Ska profilen följa med i apparnas backuper?
6. **Integritet.** Profilen innehåller bara lagnamn, logga och färg, inget om spelare. Det ska den fortsätta göra.

### Förslag på ordning
1. Prova på en iPad om en installerad app ser en profil som skapats i Safari (fråga 1).
2. Bestäm profilens form (fråga 3) och nyckelns format.
3. Lägg profilen på startsidan.
4. Ändra Matchanalys först (minst ändring), sedan Teambuilder och Tracker. Playbook sist, om alls.
5. Varje app får en ny version enligt sina egna versionsregler, och ändringen provas i en webbläsare och på en iPad.

## Beslut: rubriktypsnitt Outfit (införs senare)

Hela den nya designen (typsnitt, färger, accent, neon, namnskylt, startsida) och den gemensamma profilen är nedskrivna i `Designbeslut_och_plan.md`, med beslut, öppna frågor och tidsuppskattning.

Big Shoulders upplevs som tungt och klumpigt. Valt som ersättare för rubriker och stora siffror: **Outfit**, vikt 600 (jämfört med Sen, Plus Jakarta Sans, DM Sans och Manrope; å, ä och ö finns i alla). Brödtexten är oförändrad (Instrument Sans).

**Införs inte nu.** Bytet görs i samband med den gemensamma profilen (se "Förslag: gemensam profil"), så att apparna och startsidan får nytt utseende på en gång. Rör inga typsnitt i apparna före det.

Omfattning: Tracker, Teambuilder, Playbook, PracticePlanner, Matchanalys och startsidan. **Inte** kompendiet och dess systersidor (se "LUGI:s designmall").

Vid införandet:
- Outfit är bredare än Big Shoulders. Rubrikstorlekarna ska minska till ungefär 80 % av dagens, och finjusteras per ställe. Testat på startsidan och PracticePlanner, inte på Tracker och Teambuilder än.
- Typsnittet bäddas in som woff2, latin-delmängden (ca 14 kB per vikt), eftersom apparna ska fungera utan nätet.
- Varje app får ny version enligt sina egna regler.

## Manualer

Startsidans kort **Manualer** öppnar `manualer.html`, som listar en manual per app. Varje manual finns som webbsida (`manualer/<app>.html`, med en fast översta rad: **Hem**, **Manualer** och **Ladda ner PDF**) och som PDF (`manualer/<namn>.pdf`), på samma sätt som målvaktskompendiet. Källan bor i respektive apps repo och kopieras hit.

Webbsidorna byggs med `node manualer/bygg.cjs`. Skriptet läser källorna från de lokala klonerna (sökvägarna kan sättas med miljövariablerna `TRACKER_HTML`, `TEAMBUILDER_HANDBOK`, `PLAYBOOK_GUIDE`, `PRACTICEPLANNER_MANUAL`, `MATCHANALYS_MANUAL` och `VIDEOANALYS_MANUAL`), lägger på översta raden och en liten webblayout, och bygger också Trackers PDF. De andra PDF:erna byggs i sina egna repon och kopieras in. Kör om skriptet efter att en källa har ändrats.

| App | Webbsida och PDF här | Källa |
| --- | --- | --- |
| Tracker | `manualer/tracker.html`, `tracker-manual.pdf` | Texten genereras ur appens hjälpvy (`#vHelp`) och ändras i Tracker-appen. Skärmbilderna tas ur appen med påhittad exempeldata (`manualer/tracker_bilder.cjs`), och sidmallen med numrerade markeringar finns i `manualer/tracker_html.cjs`. Hjälprubriker som inte finns i mallen hamnar sist under "Mer i appen". |
| Teambuilder | `manualer/teambuilder.html`, `teambuilder-handbok.pdf` | `docs/handbok.html` och `docs/teambuilder-handbok-v<N>.pdf` i `trenchrox/teambuilder-handboll`. Repot är privat, så kopian här är offentlig. |
| Playbook | `manualer/playbook.html`, `playbook-guide.pdf` | `docs/guide.html` och `docs/Playbook-guide.pdf` i `trenchrox/playbook-handboll` (PDF med `node docs/make_guide_pdf.cjs`). |
| PracticePlanner | `manualer/practiceplanner.html`, `practiceplanner-manual.pdf` | `docs/manual.html` och `docs/practiceplanner-manual.pdf` i `trenchrox/practiceplanner` (PDF med `node docs/make_manual_pdf.cjs`). Skärmbilderna ligger inbäddade i sidan. |
| Matchanalys | `manualer/matchanalys.html`, `matchanalys-manual.pdf` | `docs/manual.html` och `docs/matchanalys-manual.pdf` i `trenchrox/match_summary` (PDF med `node docs/make_manual_pdf.cjs`). |
| Videoanalys | `manualer/videoanalys.html`, `videoanalys-manual.pdf` | `docs/manual.html` och `docs/videoanalys-manual.pdf` i `trenchrox/videoanalys` (PDF med `node docs/make_manual_pdf.cjs`). Skärmbilderna är inbäddade i sidan. |

**Regel för alla appar (infört 2026-12-07):** manualerna skrivs inte om vid varje ändring. Varje app samlar ändringar i en lista i sitt repo och skriver om manualen när listan har tio. Det som kopieras hit (`manualer/`) uppdateras då, inte tidigare. Se "Manualen: samla tio ändringar" i respektive repos `CLAUDE.md`.

Sidantalen på `manualer.html` ska stämma med PDF:erna. Målvaktskompendiet och dess PDF:er är inga appmanualer och ligger utanför `manualer/`.

## Övningsbank video (i kompendiet)

Kapitel 9 i `malvaktskompendium_html_v1.html` visar filmer till övningarna i Övningsbanken. Så länge listan är tom står **Kommer snart** kvar. Sidan läser `video/videor.json` när den öppnas från en webbadress (inte direkt från fil) och visar då filmerna grupperade efter övningskod (RE = Reaktion, PO = Position, ST = Styrka, UK och SF = Utkast och straffar). Kapitlet skrivs inte ut.

**Lägga till en film** (kräver skrivrätt till repot):
1. Koda om filmen: `ffmpeg -i in.mov -vf "scale=-2:720" -c:v libx264 -crf 26 -preset slow -c:a aac -b:a 96k -movflags +faststart RE1.mp4`. Håll filerna under cirka 30 MB. GitHub varnar vid 50 MB och stoppar vid 100 MB.
2. Lägg filen i `video/`, döpt efter koden (`RE1.mp4`, `PO3.mp4` …). Filnamn får bara innehålla bokstäver, siffror, `-`, `_` och `.`, och sluta på `.mp4`.
3. Valfri förhandsbild: `ffmpeg -i RE1.mp4 -frames:v 1 -vf scale=-2:360 RE1.jpg`.
4. Lägg en rad i `video/videor.json`: `{"kod":"RE1","titel":"Spegeln","fil":"video/RE1.mp4","poster":"video/RE1.jpg","text":"Kort beskrivning."}` (`poster` och `text` är valfria).
5. Pusha. Sidan visar filmen så fort Pages har byggt om.

**Tittare kan inte lägga till något.** Sidan är statisk och har ingen uppladdning: det finns inget i vyn som skriver till `video/` eller `videor.json`, och Pages kan inte ta emot filer. Bara den som kan pusha till repot kan lägga till eller ta bort filmer. Filmerna visas med `controlsList="nodownload"` och utan högerklicksmeny, vilket bara avskräcker. Den som vill kan alltid hämta filen via webbadressen, som för alla publika filer på Pages.

## Träna hemma (nedladdning i kompendiet)

Kapitlet "Träna hemma" skrivs inte ut från sidan. Det finns en länk i menyn (på bred skärm) och en knapp sist i kapitlet som laddar ner `Trana_hemma_malvakt_LUGI.pdf` (en A4-sida, gjord av klubben). Vill ni byta PDF, lägg den nya filen i repots rot och ändra de två länkarna (`#dl-hemma` och `#dl-hemma-ch`) i `malvaktskompendium_html_v1.html`, eller behåll filnamnet.

## Utespelare: Grunder och skott, och Korskörning

**Startsidan** (ny uppställning från 2.9): överst rubriken med bollen, klubben (logga, namn, aktivt lag, **Ändra**) och temaknappen. Till vänster verktygen: fyra fotokort (Teambuilder, Tracker, Playbook, PracticePlanner), två små (Matchanalys och Videoanalys) och en rad med senaste backup. Till höger **Inlärningsmaterial** (målvaktskompendiet, Grunder och skott, Korskörning, Manualer) och påminnelsen om barn och GDPR. På smal skärm ligger allt i en spalt. Heter **verktyg** på sidan, inte appar.

- **Bilder:** korten använder `bilder/start/*.webp` och, för Tracker, `bakgrund.jpg`. Bilderna får aldrig visa barn.
- **Ljust läge på startsidan:** ljust (pappersfärg) är standard. Knappen uppe till höger växlar till mörkt, valet sparas i `localStorage` under `startsidan.tema` (`morkt`/`ljust`). Mörkt läge är klassen `morkt` på `<html>`.
- **Grunder och skott** (`utespelare.html`) ser ut som målvaktskompendiet (samma vänsterspalt, kapitelark, kort och typsnitt) och har handbokens innehåll som riktig HTML: Introduktion, 1 Grunder, 2 Skotteknik, 3 Fart i spelet, Rebounder, 4 Övningsbank (34 övningskort) och Träna hemma. Bilderna ligger inbäddade. I vänsterspalten finns **Hem**, **Ladda ner PDF** (`Grunder_och_skott_utespelare.pdf`, v3, 27 sidor, gjord av klubben, utan löpskott) och länk till Korskörning. Sidan är handunderhållen HTML härledd ur PDF:en: byts PDF:en måste texten i `utespelare.html` uppdateras med. `utespelare_omslag.webp` används inte längre.
- **Korskörning** (`korskorning.html`) är övningar där utespelare och målvakter tränar samtidigt, i samma utseende som kompendiet och Grunder och skott (vänsterspalt med **Hem**, **Ladda ner PDF** och länkar till de två handböckerna, ett kapitelark per rubrik). Texten bor i `Korskorning_utespelare_malvakter.md`. `node tools/bygg_korskorning.cjs` gör om den till `korskorning.html` och `Korskorning_utespelare_malvakter.pdf` (byggs ur sidan, A4 stående). CSS, märke, omslagsbild och skript hämtas vid bygget ur `malvaktskompendium_html_v1.html` och `utespelare.html`, så kör om skriptet när de ändras. Skriptet förstår bara det md-filen använder: rubriker, stycken, punktlistor, tabeller, fet och kursiv.

Koderna i Korskörning (SK, FP, FS, HA, LK, PO, UK, SF och RE) pekar på övningar i Grunder och skott, målvaktskompendiet (Övningsbanken) och Placering i mål.

## Svitbandet

`svitband.js` i repots rot är källan till bandet som ligger överst i alla appar (Hem, byte mellan apparna, klubbens namn och logga ur `svit_session`, bara visning). Varje app har en kopia som eget `<script data-app="…">` längst ner i sin fil. Koden ska vara lika i alla kopior: ändra här och kopiera till Tracker, Teambuilder (`src/shell.html`, bygg om), Playbook, PracticePlanner och Matchanalys (`src/index.template.html`, bygg om). Startsidan har inget band. Lagval i bandet är inte byggt: det kräver att apparna kopplas till profilen först (se `Designbeslut_och_plan.md`). Matchanalys är utgråad i bandet tills appen är klar, som på startsidan. Videoanalys (`trenchrox/videoanalys`, egen app som byggs i sitt eget repo) är klickbar sedan 2026-12-03. Adresserna står i `APPAR` i `svitband.js`; ändras en av dem: kopiera till alla appar och bygg om.

## Ikoner (infört 2026-12-25)

Varje app har en ikon, och sviten en (bollen). De visas som flikikon, i svitbandet och i startsidans kort. Allt byggs av `tools/bygg_ikoner.py`: ändra en ikon där och kör skriptet, så skrivs `ikoner/*.svg`, ikonerna i `svitband.js`, bandets kopior, flikikonerna i alla appar och ikonerna i startsidans kort. Bygg sedan om Teambuilder och Matchanalys och höj versionerna.

Ikonerna har genomskinlig bakgrund och svitens gula (`#fcab00`). Det mörka i dem blir vitt på mörk botten. De är inga appikoner för iPads hemskärm: en sådan måste ha fylld bakgrund och finns inte än.

## Filma övningar

`Filma_ovningar_tips.md` i repots rot har tips för hur man filmar en övning så att den går att analysera och beskriva, och vad som gäller för barn och integritet. Lägg aldrig filmer eller bilder med barn i det här repot, filerna är publika.

## Gemensam ID- och datastandard

`suite-schema.md` i repots rot är sviteövergripande ID- och dataformat (version 1, med tillägg 2026-11-18): ID-prefix, övningskoder, dataformat för träningsgrupper, övningar, pass och planbilder (`diagram@1`) samt export och import.

- Filen är en **kopia** som ska vara lika i alla repon (PracticePlanner, Playbook, Tracker, Teambuilder, Match Summary och handbollssviten). Ändra den inte här för sig: uppdatera alla kopior samtidigt.
