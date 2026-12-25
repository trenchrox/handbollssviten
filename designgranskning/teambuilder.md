# Designgranskning: Teambuilder 2.20

Granskad fil: `/home/user/teambuilder-handboll/teambuilder.html` (källa i `src/`). Ingen kod ändrad.
Skärmar: 1440×900 (dator) och 1180×820 (iPad liggande), mörkt och ljust läge. Stående iPad är inte granskad.
Skärmbilder och skript: `/tmp/claude-0/-home-user/13c048d6-2000-51f7-bb69-43ef4ff22dfc/scratchpad/svit/tb/`.

## Funktionsporträtt
Tränare för ett ungdomslag med 30–50 spelare i tre serienivåer. Appen används inför träning (närvaro, jämna grupper, på iPad i hallen) och inför matchhelger (uttagning per nivå, hemma eller borta, i lugn och ro vid dator eller iPad). Huvudhandlingen är att få fram lag som går att visa upp och skriva ut. Sedan kommer att hålla truppen och bedömningarna aktuella. På spel står barnens integritet: bedömningarna (gradering, försvar, spelplats) får aldrig synas för spelare eller föräldrar. Antagande: skärmen visas ibland för andra, till exempel när grupperna läses upp.

## Helhetsintryck
Appen är formad av sin uppgift. Uttagningsvyn, positionsplanen och utskrifterna är tydliga, och importen med "slå ihop eller ersätt" är bäst i sviten. Det som avviker är två saker. Den öppna nivåfiltreringen räknar med den PIN-skyddade spelplatsen, och bedömningen ligger öppen i spelardialogen tills en PIN är satt. Dessutom är alla flöden byggda som smala dialoger utan tangentbordsstöd, och det märks mest i "Nytt tillfälle". Viktigast är punkt 1.

## Blockerar

1. **Det öppna nivåfiltret avslöjar spelplatsen** – Spelare, Positioner, Träning och Cup: filtret "Nivå 1/2/3" (`inSel`, `src/app.js` rad 110)
   Vad: med appen låst visar filtret "Nivå 2" även spelare med etiketten Nivå 1 eller Nivå 3. I mitt prov kom sju sådana spelare fram, och räknarna blev 16, 23 och 19 i stället för 16 per nivå. Orsaken är att filtret använder spelplatsfördelningen när den finns. Den som ser skärmen kan alltså läsa ut vilka spelare som har fått poäng på en annan nivå.
   Varför: spelplats är en bedömning och ska ligga bakom PIN. Det är appens egen regel, och den är inte förhandlingsbar.
   Riktning: låst läge filtrerar bara på den öppna serienivån. Spelplatsen får styra filtret först när appen är upplåst. Jag har inte kontrollerat om avsikten är en annan, så bekräfta det först.

## Skaver

2. **Utan PIN ligger bedömningen öppen i spelardialogen** – Ny spelare och Redigera spelare (`src/app.js` rad 1518)
   Vad: PIN är valfri i välkomstrutan. Utan PIN visar spelardialogen gradering, försvar och spelplats direkt, medan fliken Nivåer kräver att man först skapar en PIN (rad 800). Samma uppgift har alltså två olika skydd.
   Varför: Nielsen 4 och 5, och integritetsregeln. Den första spelaren läggs ofta in med andra bredvid.
   Riktning: samma regel på båda ställen. Bedömningsdelen i dialogen visar "Skapa PIN" tills en PIN finns.

3. **Dialogerna saknar tangentbordets grunder** – alla dialoger (`modal`, `src/app.js` rad 672)
   Vad: Esc stänger ingen dialog (provat i Gruppnamn, PIN och Ny spelare). Enter skapar inte i "Nytt tillfälle" och startar inte i välkomstrutan. Markören står inte i namnfältet i "Ny spelare" och "Nytt tillfälle". Fokus vandrar ut bakom dialogen med Tab. Dialogerna har ingen `role`. PIN-rutan och Gruppnamn gör rätt: fokus i fältet och Enter fungerar.
   Varför: WCAG 2.1.1, 2.4.3 och 4.1.2, Jakobs lag.
   Riktning: lägg beteendet i den gemensamma `modal`-funktionen, så får alla dialoger det på en gång.

4. **De två viktigaste formulären är trängre än skärmen** – Ny/Redigera spelare och Nytt tillfälle (`uttagOccForm`, rad 2358)
   Vad: dialogen är 460 px bred. "Nytt tillfälle" har 1 136 px innehåll i 840 px höjd, och med fyra lag, två dagar, singel eller dubbel, hemma eller borta och motståndare ligger "Skapa" långt under kanten. Spelardialogen fyller hela höjden och "Spara" syns inte utan rullning. Det gäller både 1440×900 och 1180×820.
   Varför: Fitts lag och Nielsen 8. Huvudhandlingen i dialogen ska alltid vara synlig.
   Riktning: knappraden fast i dialogens nederkant. "Nytt tillfälle" som bred dialog eller egen sida, med lagen som en tabell (lag, dag, möte, hemma/borta, motståndare på en rad).

5. **Viktiga besked försvinner efter två sekunder** – Seriespel, efter uttagning (`toast`, rad 660 och 2570)
   Vad: "5 platser går inte att fylla med spelarna som finns" visas som en ruta i 2,2 sekunder och ligger då ovanpå knappen "+ Lägg till spelare". Etiketterna "2 saknas" per lag står kvar, men summan försvinner.
   Varför: Nielsen 1 och 9. Ett besked som kräver handling ska stå kvar.
   Riktning: en fast rad överst i tillfället, bredvid "Två dagar … 5 matcher totalt". Toast bara för kvitton som "Uttagningen är klar".

6. **Svart, vit och vinröd betyder två saker** – Träningsgrupper och Cup
   Vad: prickarna framför namnen visar serienivå (svart, vit, vinröd). Grupperna heter och färgas Svart, Vit och Vinröd. I Grupp Vinröd betyder en vinröd prick alltså nivå 3, inte gruppen.
   Varför: färg ska koda en sak (Nielsen 4, gestaltlagen om likhet).
   Riktning: visa nivån som en liten siffra eller etikett, som i spelarkorten ("NIVÅ 2"), och låt färgen tillhöra västen.

7. **För svag kontrast på knappar och hjälptext** – hela appen (`src/style.css` rad 17 och 45)
   Vad: vit text på den blå primärknappen är 3,65:1 i mörkt läge (alla primärknappar och valda flikar, 12,5–16 px). Hjälptexter, positionskoder och "1 matcher" ligger på 2,3–3,5:1 i mörkt läge och 2,4–2,8:1 i ljust.
   Varför: WCAG 1.4.3 kräver 4,5:1. Hallar har dåligt ljus.
   Riktning: mörkare blå bakom vit text (den ljusa lägets #0071e3 klarar sig bättre) och ljusare grå för hjälptext i mörkt läge, mörkare i ljust.

8. **Musen och tangentbordet får lite på dator** – hela appen (`src/style.css` rad 60)
   Vad: `user-select: none` gäller allt utom textfält, så en laglista går inte att markera och klistra in i ett mejl. Det finns tre hovringsregler i appen. Spelarbrickorna i grupperna är `div`ar: de flyttas bara med drag, och de nås inte med Tab. Att låsa ihop två spelare kräver långtryck.
   Varför: WCAG 2.1.1, Jakobs lag.
   Riktning: tillåt markering i listor och resultat, ge klickbara kort och brickor hovring och fokusram, och ge flytt och låsning en väg via dialogen som redan öppnas vid klick.

## Puts

9. **Nivåfliken är en lång rulle** – Spelare › Nivåer. Varje spelare tar cirka 190 px, så 48 spelare blir runt 9 000 px. Det går inte att se två spelare bredvid varandra när man bedömer. En tät tabell med en rad per spelare gör bedömningen jämnare.

10. **Cupens verktygsrad har åtta lika tunga knappar** – Cup, resultatvyn. "Slumpa om", "Lägg till spelare", "Ändra närvaro", "Skriv ut laglistor", "Skicka för granskning", "Läs in granskning", "Balans" och "Ta bort" i två rader. Gruppera: ändra lagen, dela lagen, och "Ta bort" för sig.

11. **Avstängd knapp utan förklaring** – Träning. "Skapa träningsgrupper" är gråad tills någon är ikryssad. "0 / 48 på plats" förklarar det indirekt. Skriv det i klartext vid knappen.

12. **Språk och småfel** – "1 matcher" (ska vara "1 match"), kolumnrubriken "Tillfäll…" är avklippt, utskriftens rubrik är "P12 Exempel IF – Jämna" (internt ord), "Kom igång" i välkomstrutan, "Tryck" och "Långtryck" även på dator, "Mörkt läge" på knappen säger läget och inte vad knappen gör.

13. **Långa namn klipps** – Spelarkort och närvarorutor. "Greta Lindqvist-Joh…" och "Alva Anders…" klipps fast det finns tom yta till höger på 1440 px.

14. **Träningsutskriften använder en tredjedel av sidan** – och målvakterna är inte markerade, fast appen lovar minst en per grupp. Position är ingen bedömning, så en markering bryter ingen regel. (Det här ligger nära smak.)

15. **Rörelse går inte att stänga av** – ingen `prefers-reduced-motion`.

## Fungerar – rör inte
- Importen: säger vad filen innehåller ("49 spelare, 2 indelningar") och låter dig välja "Slå ihop" eller "Ersätt allt". Fel fil ger ett begripligt besked.
- Utskrifterna: bara namn och lag, inga bedömningar. Fotnoten "* gäst från annan nivå" förklarar markeringen.
- Uttagningsvyn: "Utespelare 10 av 10", gästetiketter, antal matcher per spelare och tabellen "Matcher per spelare".
- Positionsplanen med tröjor och antal per position.
- Exporttexterna i Inställningar som säger exakt vad varje fil innehåller och vem den får delas med.
- PIN-rutan: fokus i fältet, Enter låser upp, "Fel PIN" tömmer fältet.
- Bekräftelserna vid radering, som säger vad som försvinner.

## Inte granskat
- Spelarsamtalen bortom frågebyggaren (själva samtalet, mål, omgångar).
- Laguppställning i cup, granskningsfilen och granskningsvyn (`src/viewer/`).
- Ledarstaben med ledare inlagda, Spelade matcher med data.
- Drag och släpp och långtryck med finger. Allt är provat i Chromium, inte på en riktig iPad.
- Hemma/borta och motståndare i utskriften (jag skrev bara ut ett tillfälle utan motståndare).
- Svitbandet hamnar sist i Tab-ordningen fast det ligger överst. Det är gemensam kod och hör till svitgranskningen.
