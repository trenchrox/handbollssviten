# Designgranskning: Matchanalys (Match Summary) 2.6

Granskad 2026-12-22 i Chromium via lokal webbserver, 1440×900 (dator, mus och tangentbord) och 1180×820 (iPad liggande, touch). Språkmodellen laddades inte ner: allt är granskat med regler och nyckelord. Påhittad data: två rapporter, fyra matcher, lagmeningar, tre spelarrader och två meningar om hälsa. Ingen kod är ändrad.

## Funktionsporträtt
En tränare klistrar in helgens matchrapport, som redan är skriven i fritext, och går igenom appens förslag mening för mening. Det sker efter matchhelgen, i lugn och ro, på iPad eller dator (antagande: lika ofta på båda), ungefär en gång i veckan under säsong. Huvudhandlingen är granskningen: bekräfta eller rätta utfall, fokusområde och grad för 10–40 meningar per rapport. Sedan läser tränaren Överblick för att bestämma vad laget ska träna på. På spel står att träningen styrs av siffror som räknats på fel underlag, att uppgifter om barn (namn, hälsa) hamnar där de inte ska, och att en säsongs granskningsarbete bara finns i en webbläsare.

## Helhetsintryck
Granska-vyn är rätt tänkt: originaltexten till vänster, ett beslut i taget till höger, färg med fast betydelse och streckat för det som är kvar. Spärren för hälsa fungerade i provet (två meningar ersattes med ▮ och fanns inte i exporten). Det som avviker mest från funktionen ligger runt granskningen: uppdelningen kan inte rättas, kvittensen efter "Dela upp" hamnar utanför skärmen, och två fasta rader överst tar höjden från det man arbetar med. Appen är inte generisk, den är ett verktyg. Viktigast är att tränaren kan rätta en felaktigt hittad match, eftersom alla "X av Y matcher" räknas på den.

## Blockerar

1. **En felaktigt hittad match går inte att rätta** – Ny rapport, den låsta raden (`src/ny.js`, `sammanfattning`, rad 67–93)
   Vad: rubriken "Spelare:" före spelarlistan blev en egen match. Rapporten visar "3 matcher" (Skurup, Ystad, Spelare), och i Överblick står "Spelare" som matchnamn bakom siffrorna. Raden låter mig bara byta nivå. Jag kan inte ta bort, döpa om eller slå ihop en match. Enda vägen är att ta bort hela rapporten, ändra texten och granska om allt.
   Varför: Överblick och Jämför räknar andel av matcher. En match för mycket ändrar nämnaren utan att det syns. Nielsen 3 (ångra) och 5 (förebygg fel).
   Riktning: i raden efter uppdelningen ska varje hittad rubrik kunna markeras "inte en match" och döpas om, innan och efter granskning. Rader som slutar med kolon och följs av en punktlista bör inte föreslås som match. (Prövat med en formulering: "Spelare:".)

## Skaver

2. **Kvittensen efter "Dela upp" hamnar under skärmkanten** – Ny rapport (`src/ny.js`, rad 163–178)
   Vad: efter knapptrycket töms textrutan och sidan står kvar överst. Rubriken "Rapporten är uppdelad" ligger på y=871 av 900 (dator). På iPad syns den inte alls. Det enda som ändras i synfältet är brickan "14" i menyn.
   Varför: Nielsen 1. Det ser ut som att texten försvann.
   Riktning: visa resultatet där formuläret var (antal matcher, meningar, uteslutna) med "Gå till Granska" som huvudknapp, eller gå direkt till Granska.

3. **Fasta rader överst tar höjden från arbetet** – varningsraden om språkmodellen och backup-påminnelsen (`src/app.js`, rad 66–100, `styles.css` rad 250)
   Vad: två rader på 61 px vardera ligger fast över alla vyer på dator, en på 79 px på iPad. Med band, rubrik och underrubrik börjar texten i Granska på y=396 (dator) och y=353 (iPad). På iPad ligger "Bekräfta → nästa" på y=831 av 820, alltså under kanten på första meningen. I lagobservationen hamnar knappen under kanten även på dator. Modellraden kommer tillbaka vid varje start, också efter att man svarat "Inte nu" i dialogen och tryckt "Dölj".
   Varför: huvudhandlingen ska vara närmast till hands (Fitts, princip 3). En varning som inte går att stänga blir bakgrund.
   Riktning: modellen som en liten statusrad i menyn eller i Granska-panelen ("enklare förslag, ladda ner"), och ett "Dölj" som gäller tills vidare. Backup-påminnelsen som en rad i menyn. Lägg "Bekräfta → nästa" fast i panelens nederkant.

4. **Granskningen har ingen tangentbordsväg** – Granska (`src/granska.js`)
   Vad: inga tangenter gör något (prövat 1, 2, B, Enter, pilar, mellanslag). Meningarna är `span` och nås inte med Tab. 14 meningar tog 23 klick, med musen fram och tillbaka mellan panelens delar.
   Varför: det här är appens repetitiva kärna (Nielsen 7, WCAG 2.1.1).
   Riktning: B, S, K för utfall, 1–3 för grad, Enter för "Bekräfta → nästa", pil upp och ned mellan meningar. Skriv tangenten på knappen. Gör meningarna till knappar.

5. **Dialogerna beter sig olika** – `bekrafta` och `meddela` (`src/ui.js`, rad 43–52 och 103–110)
   Vad: "Ta bort rapport?", "Förbättra förslagen?" och alla meddelanden får inget fokus (fokus står på `body`), stängs inte med Esc och svarar inte på Enter. Namn-, lag- och områdesdialogerna gör allt detta rätt. Inget i appen reagerar på hovring: den enda `:hover`-regeln hör till svitbandet.
   Varför: Nielsen 4, WCAG 2.4.3.
   Riktning: samma dialoggrund för alla: fokus på den ofarliga knappen, Esc avbryter, Enter bekräftar. Hovring på kort, rader, segment och meningar.

6. **Backup-exporten ger ingen kvittens** – Inställningar → Backup (`src/backup.js`, rad 28–33)
   Vad: efter "Exportera backup" står "Senaste backup: Aldrig" kvar, och raden "det finns ändringar som inte ligger i någon backup" ligger kvar överst. Båda rättas först när man byter vy eller laddar om.
   Varför: Nielsen 1, och offline-regeln: användaren måste kunna lita på vad som är säkrat.
   Riktning: uppdatera datumet och ta bort påminnelsen direkt, och visa filnamnet som sparades.

7. **Första rapporten kräver förberedelser som appen kunde göra själv** – Ny rapport, tomt läge
   Vad: först "Skapa säsong", sedan står Nivå på "Ingen nivå ännu". Felet "Skapa eller välj en nivå först" kommer först när man trycker "Dela upp". Samtidigt skapar appen nivåer själv ur rubrikerna: min rapport fick "Nivå 1" som rapportens nivå fast matcherna var nivå 2 och 3.
   Varför: Nielsen 5. Steget skyddar inte mot något.
   Riktning: låt nivån vara valfri och ta den ur rubrikerna. Fråga bara när rubrikerna saknar nivå.

8. **Överblicken väger inte underlaget** – Överblick (`src/overblick.js`)
   Vad: under rubriken "Träna på nu" stod tre områden med en mening i en match vardera, i samma form som det område som hade tre. "Fart i anfallet" stod samtidigt högst under Träna på nu och under Styrkor, utan att listorna hänvisade till varandra. Trenden är ett streck vars förklaring bara finns som hovringstext, som inte finns på iPad.
   Varför: rubriken är en uppmaning, och beslutet gäller vad barn ska träna på.
   Riktning: skilj "nämnt en gång" från återkommande (egen grupp eller dämpad rad), märk områden som finns i båda listorna, och skriv ut trenden i ord när det finns underlag.

9. **Tryckytorna är små för finger** – iPad liggande
   Vad: en mening i texten är 26 px hög och ligger kant i kant med nästa. Segmentknapparna för utfall och grad är 40 px höga och 72 respektive 97 px breda, radernas knappar 36 px, pennan 30 px.
   Varför: Apples riktlinje är 44 px. Fel mening eller fel grad ger fel statistik.
   Riktning: större radavstånd och luft mellan meningarna, 48 px höga segment på pekskärm.

## Puts

10. **Appen har två namn** – "Match Summary" i fliktitel, under lagnamnet, i backupens filnamn och i felmeddelandet; "MATCHANALYS" i svitbandet och på startsidan. Välj ett.

11. **"Avvisa" och "Inga förslag"** – Granska. "Avvisa" kan läsas som "förslaget är fel" eller "ta bort meningen". Utan förslag (5 av 14 meningar utan modell) står "Inga förslag. Välj Annat." och kräver ett klick till innan listan med 13 områden visas. Öppna listan direkt, och kalla knappen efter vad som händer.

12. **Nyckeltalsrutorna överst i Överblick** – fyra likadana rutor, där bara "Ogranskade i kön" går att trycka på. Rapporter, matcher och bekräftade meningar är underlag, inte svar. Gör dem till en rad text och låt "Träna på nu" börja högre upp.

13. **Värmekartan med få helger** – med en helg ligger kolumnen längst till höger, 800 px från områdesnamnet. Cellen "3/3" är grå och säger inte vad som är behov och vad som är styrka förrän man läser förklaringen under.

14. **Inställningar visar utvecklaruppgifter först** – Lag-ID (UUID), modellens namn och revision, databas, datamodell och exportformat ligger före fokusområden och backup. Kategorin för egna områden visas som "Eget eget". Flytta det tekniska sist eller till utvecklarläget.

15. **Svag text** – "Match Summary" under lagnamnet 2,8:1 (11 px), "Säsong" 3,5:1, versionen 1,9:1, trendstrecket 2,8:1, "Avvisa" 4,3:1. Fokusramen på en vald segmentknapp är mörk mot fylld yta och syns knappt. "grad Ø 2,0" förutsätter att man kan tecknet.

16. **Backuptexten nämner inte spelarrader** – texten säger att exporten är "utan hälsa, frånvaro och familj". Spelarnoteringar med förnamn följer med (min fil innehöll "Alva"). Det är enligt designen, men säg det där filen skapas.

## Fungerar – rör inte
- Granska-vyns grundform: texten i sitt sammanhang, en mening i taget, streckat = kvar, färg med en betydelse, "Bekräfta → nästa" som hoppar vidare och ett klick när förslaget stämmer.
- Spärren: hälsomeningar blir ▮ i texten, räknas som "Uteslutna (sparas inte)" och finns inte i exporten.
- Lagobservationen: fältet börjar tomt, och i listorna visas bara omformuleringen utan namn.
- "Visa varför"-raden och den ärliga texten om att förslagen är enklare utan modell.
- Varje stapel och värmekartecell öppnar meningarna bakom, och den listan stängs med Esc.
- Importen: fel fil ger ett tydligt besked, rätt fil visar vad som läggs till innan något skrivs.
- Tomma lägen som säger vad som saknas och var man gör det (Granska, Jämför säsonger).

## Inte granskat
- Förslag med språkmodellen, "Möjligt nytt område" och omräkning av exempel.
- Jämför säsonger med två säsonger (bara tomt läge).
- Att fullfölja en sammanslagning vid import.
- Service worker och offline (blockerad i provet), riktig iPad och Safari, stående format, Testbänken.
