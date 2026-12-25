# Designgranskning: Playbook 2.4

Granskad fil: `/home/user/playbook-handboll/playbook.html`. Körd i Chromium via lokal server, 1440×900 (mus och tangentbord) och 1180×820 (touch), mörkt och ljust läge, tomt läge och med åtta mönster i banken. Inbäddat läge provat i en iframe på samma adress. Ingen kod är ändrad.

## Funktionsporträtt
En handbollstränare ritar spelmönster på en halvplan: ställer ut brickor, drar banor (löpväg, passning, löpväg med boll, skott) i upp till sju steg, spelar upp och sparar i en bank. Ritandet görs i lugn och ro hemma, på iPad liggande eller dator (antagande: båda används). Visningsläget används i hallen, med plattan vänd mot laget under en timeout, alltså under tidspress och på armlängds avstånd. Huvudhandlingen är att rita ett mönster och spara det. Därefter att hitta det i banken och visa det. På spel står ritat arbete som inte sparats, och att banken bara finns i en webbläsare. PracticePlanner använder dessutom ritytan inbäddad för planbilder.

## Helhetsintryck
Ritytan är genomarbetad och formad av ämnet: planen, brickorna med positionsnamn, de färgkodade bantyperna och stegen är handboll, inte en mall. Visningsläget är rätt tänkt för hallen. Det som brister ligger runt ritytan: appen säger aldrig vilket mönster du arbetar i eller om det är sparat, och ett osparat utkast försvinner utan fråga när du öppnar något annat. Raden för en vald bana är trasig i layouten och halverar planen. Viktigast är att skydda osparat arbete.

## Blockerar

1. **Osparat arbete försvinner utan fråga** – Bank: "Öppna", "Visa" och "+ Nytt mönster" (rad 1800–1821)
   Vad: har du ritat något som inte är sparat och sedan öppnar ett annat mönster eller trycker "+ Nytt mönster", ersätts ritytan direkt. Ångra-listan töms samtidigt, så det går inte att få tillbaka. Provat: nio brickor utställda, "Öppna" på ett annat kort, ingen dialog, utkastet borta.
   Varför: huvudhandlingen är att rita och spara. Nielsen 5 (förebygg fel) och 3 (kontroll och frihet). "Rensa" frågar först, men de här tre gör samma sak utan fråga.
   Riktning: håll reda på om ritytan har osparade ändringar. Fråga då "Spara, kasta eller avbryt" innan den byts ut, eller lägg det gamla utkastet i papperskorgen så att det går att hämta.

## Skaver

2. **Raden för vald bana är trasig och halverar planen** – ritytan, `#pathBar` (rad 456–464, CSS rad 218 och 288)
   Vad: när du trycker på en bana ställs knapparna "Flytta till steg 1–7" under varandra i stället för på rad. Raden blir 273 px hög. På iPad krymper planen från 644 till 371 px och hela bilden hoppar. Orsaken syns i CSS: `.toolbar .grp` har `display:flex`, men gruppen i `.pathbar` omfattas inte.
   Varför: att rätta en bana är en del av huvudhandlingen, och just då behöver man se planen. Nielsen 4 och 8.
   Riktning: stegknapparna på en rad som i verktygsraden, och låt raden ligga över planens överkant i stället för att trycka ner den.

3. **Appen säger inte vilket mönster du arbetar i eller om det är sparat** – ritytan
   Vad: efter "Spara" eller "Öppna" visas namnet i en ruta i 2,2 sekunder. Sedan står det ingenstans i ritytan (bara i visningsläget). Det finns ingen markering för osparade ändringar. "Rensa" följt av "Ångra" ger tillbaka brickorna men inte mönstrets namn och koppling: nästa "Spara" skapar en dubblett, och försvarsväljaren visar "Inget" fast sex försvarare står på planen (provat).
   Varför: Nielsen 1 (systemets status) och katalogens "osynlig sparning". Tränaren kan inte veta om ändringen hamnar i rätt mönster.
   Riktning: visa mönstrets namn fast i verktygsraden, med "osparat" bredvid när något ändrats. Låt Ångra återställa hela utkastet, inte bara brickor och banor.

4. **Verktygsraden tar höjd som planen behöver** – ritytan, `.toolbar` (rad 414–454)
   Vad: verktygen bryts på två rader (112 px) i både 1440 och 1180 bredd, och tre rader i inbäddat läge på iPad. Planen är höjdbegränsad: på 1440×900 står cirka 250 px tomt på var sida om den. Menyn är dessutom gömd bakom en knapp i ritvyn även på dator, utan att planen blir större av det.
   Varför: arbetsytan ska få den dimension som är knapp. Princip 3 och 4.
   Riktning: flytta sällan använda val (Visa, Försvar, hastighet) till sidopanelen bredvid brickorna, så att verktygsraden ryms på en rad.

5. **För små tryckytor på iPad för det man använder mest** – ritytan
   Vad: stegknapparna är 27–30 × 36 px, bantyperna 36 px höga och bollen 23 px i diameter (17 px på dator) med bara själva cirkeln som träffyta (rad 1006, 1228).
   Varför: Apples riktlinje är 44 × 44 för finger. Steg byts för varje del av mönstret, och bollen ligger ofta kant i kant med en spelare.
   Riktning: stegknappar på minst 44 px, och en osynlig större träffyta runt bollen.

6. **Tangentbordet gör nästan ingenting på dator** – hela appen
   Vad: Ctrl+Z ångrar inte, Delete tar inte bort vald bana, Esc avmarkerar inte banan, mellanslag spelar bara upp i visningsläget (rad 1652–1655). Enter sparar inte i "Spara spelmönster". Fokus vandrar ut bakom dialogen med Tab. Ingen knapp reagerar på hovring: filens enda hovringsregel hör till svitbandet.
   Varför: Jakobs lag och Nielsen 7. Den som ritar vid en dator förväntar sig de här genvägarna.
   Riktning: Ctrl+Z, Delete, Esc, mellanslag och Enter i dialogen, plus hovring på knappar och brickor.

7. **Svag text i ljust läge** – ljust tema
   Vad: uppmätt kontrast: etiketter ("Läge", "Anfall") 2,8:1, menyns statusrad 2,5:1, brickan "Boll" 2,7:1, anfallsbrickorna i panelen 3,6:1. I mörkt läge ligger etiketterna på 2,8:1 i 10,5 px.
   Varför: WCAG 1.4.3 kräver 4,5:1. Ljust läge väljs ofta just för ljusa hallar.
   Riktning: mörkare grått och mörkare guld och grönt i ljust läge, och etiketter på minst 12 px.

## Puts

8. **Ord och språk i verktygsraden** – "Play" och "Reset" bredvid "Ångra", "Rensa" och "Spara". "Reset" (spola tillbaka) och "Rensa" (töm ritytan) liknar varandra men har olika följder. Knappen "Normal" visar ett läge utan att säga att det är hastighet. "Visa" betyder två saker: banor och nummer i ritytan, visningsläge på bankkortet. Välj svenska rakt igenom ("Spela upp", "Från början") och "Hastighet: normal".

9. **Meddelanderutan täcker planen** – `.toast` (rad 339). Varje ritad bana ger en ruta nederst mitt på planen i 2,2 sekunder, över anfallande målvakt och ofta bollen. I banken täcker den "Töm papperskorgen". Lägg den utanför planen, till exempel i verktygsraden.

10. **Bankens kort är stora** – 356 × 568 px, tre per rad, en och en halv rad per skärm på 1440×900. Miniatyren visar hela halvplanen ner till mittlinjen och saknar brickornas namn. Beskär till där brickorna står och visa fler kort.

11. **Radera frågar fast det finns papperskorg** – rad 1836. Bekräftelsen skyddar inte mot något, eftersom mönstret går att återställa. Radera direkt och erbjud "Ångra" i rutan. Papperskorgen ligger sist på sidan och visar inte när något raderades.

12. **Inbäddat läge** – "Klar" ligger mitt i översta raden mellan titeln och verktygen. Titeln har fast bredd 516 px och tvingar ner verktygen. "Avbryt" frågar med webbläsarens egen ruta (`confirm`, rad 2049) medan resten av appen har egna dialoger. Lägg "Avbryt" och "Klar" tillsammans i ena kanten och låt titeln krympa.

13. **Inställningar och backup** – väljarna är 1060 px breda för fyra alternativ. Sidan blandar inställningar, backup, hjälp och nollställning. Det finns ingen uppgift om när banken senast exporterades.

14. **Småsaker** – temaknappen visar "Mörkt läge" i mörkt läge (läge eller handling?). Två tryck på samma bricka i panelen ger två likadana på samma plats (provat med VK). "MV" finns under både Anfall och Försvar. Pilarna ⬇ ⬆ ☾ är tecken medan övriga ikoner är ritade.

## Fungerar – rör inte
- Ritandet: brickan följer med medan banan dras, passningen flyttar bollen, och varje steg börjar där det förra slutade.
- Bantypernas färger med färgrutan i knappen, och stegnumret på varje bana.
- Visningsläget: allt redigerings-UI borta, knappar på 52–58 px, Esc och mellanslag fungerar.
- Import som frågar "Slå ihop" eller "Ersätt allt", och tydliga besked vid fel fil och tom bank.
- Papperskorgen med "Återställ".
- Planen i ljust läge är tydlig och läsbar.
- Inbäddat läge håller sig skilt från banken och skickar rätt meddelanden (`svit:ready`, `svit:diagram`).

## Inte granskat
- Riktig iPad med finger i Safari och som installerad app.
- Att dra en bricka ur panelen och att dra den av planen för att ta bort den (bara tryck provat).
- Stående format (hoppas över enligt regel).
- Service worker och offline.
- Flödet hela vägen in i PracticePlanner (bara Playbooks sida av inbäddningen).
- Miniatyrerna med olika mönster: mina testmönster var lika varandra.
