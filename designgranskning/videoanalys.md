# Designgranskning: Videoanalys (v1.25)

Granskad fil: `/home/user/videoanalys/videoanalys.html`. Ingen kod är ändrad.

Så gjordes granskningen: appen kördes i Chromium via en lokal server, i 1440×900, 1920×1080 och 1180×820, mörkt och ljust läge. Mappväljaren går inte att öppna utan en människa, så `showDirectoryPicker` ersattes i testet med en mapp i webbläsarens egna filsystem (OPFS) med en 40 sekunders testfilm. Spelarna kom från en påhittad `teambuilder`-databas i testprofilen (14 spelare, formen enligt `INTEGRATION.md`).

## Funktionsporträtt
En tränare vid en dator med Chrome eller Edge, mus och tangentbord, går igenom en inspelad match efteråt. Det tar en timme eller mer per match och görs någon gång i veckan (antagande). Huvudhandlingen är att tagga en händelse medan filmen går och koppla rätt spelare till den. Sedan kommer klipp, ritning på stillbild och spellistor att visa för laget. På spel står timmar av taggning som bara finns i en webbläsare, och att fel spelare kopplas till en händelse.

## Helhetsintryck
Grunden är genomtänkt: kortkommandon för nästan allt, tydliga lägen när mappen saknas eller webbläsaren inte räcker, och en import som visar vad filen innehåller. Formen avviker mest från funktionen i själva taggögonblicket. Bilden försvinner ur synfältet när man ska välja spelare, och tangentbordet räcker inte hela vägen. Appen känns inte generisk, men den har ärvt Trackers smala spalt och staplade kort i en vy där videon borde bestämma. Viktigast: håll bilden synlig medan man taggar.

## Blockerar

1. **Bilden försvinner när man taggar** – spelarvyn, `openEditor` (rad 1661–1668) och klippeditorn
   Vad: en tagg (tangent 1–9 eller Tagga-menyn) öppnar editorn under spelaren och sidan rullar dit. På 1440×900 och 1180×820 syns då bara de nedersta 130 px av bilden. På 1920×1080 syns ungefär två tredjedelar. Sparar man ett klipp (K) rullar bilden bort helt. På 1920 är det samtidigt 285 px tomt på var sida om spalten.
   Varför: man väljer spelare genom att titta på bilden. Huvudhandlingen kräver alltså att man rullar upp och ner för varje tagg. Nielsen 6 (igenkänning före minne).
   Riktning: lägg editorn bredvid bilden på bred skärm, eller som en panel över nederkanten, så att den pausade rutan alltid syns hel. Rulla aldrig bort videon.

## Skaver

2. **"Klar (Enter)" fungerar inte, och spelare går inte att välja med tangentbordet** – taggeditorn, `renderEditor` (rad 1677–1724), tangenthanteraren (rad 2855–2896)
   Vad: Enter gör ingenting i editorn, varken med markören i sökfältet (där den hamnar) eller utan fokus. Skriver man "kim" eller "7" filtreras listan till en spelare, men Enter väljer inte den. En tagg med spelare blir: siffertangent, skriv, musklick på spelaren, Esc. Esc stänger och fortsätter filmen, men det står ingenstans.
   Varför: knappen lovar något som inte händer (Nielsen 1 och 4). Taggning görs hundratals gånger per match, så varje byte mellan tangentbord och mus kostar (Nielsen 7).
   Riktning: Enter i sökfältet väljer den enda träffen eller den första. Enter en gång till stänger och spelar vidare. Siffror i sökfältet matchar tröjnummer direkt. Skriv ut både Enter och Esc på knapparna.

3. **Det går inte att hoppa några sekunder** – spelaren, `stepFrames` (rad 1421) och tangenthanteraren
   Vad: pilarna flyttar en bildruta (0,04 s). Alt + pil hoppar till nästa tagg. J, L, Shift + pil och upp/ner gör ingenting. Vill man se om en situation fem sekunder bakåt får man dra i tidslinjen, som är 1066 px bred. För en match på 60 minuter blir det cirka 3,4 sekunder per pixel (uträknat, inte provat med en lång film).
   Varför: "se om det där" är det vanligaste man gör i videoanalys efter att spela och pausa. Jakobs lag: alla videospelare har ett sådant hopp.
   Riktning: Shift + pil (eller J och L) för 5 sekunder, och knappar för samma sak bredvid spela-knappen.

4. **Markeringarna på tidslinjen går inte att använda** – `#ticks`, `renderTicks` (rad 1577)
   Vad: varje tagg är ett streck på 3×10 px. Det går inte att klicka på och visar inget när man pekar (`pointer-events: none`, ingen titel). Två taggar med en halv sekunds mellanrum hamnar i samma streck.
   Varför: tidslinjen visar var något hänt men låter en inte gå dit. Fitts lag, och Nielsen 6.
   Riktning: större, klickbara markeringar med taggtyp och tid vid hovring, eller en zoomad tidslinje runt nuvarande läge.

5. **Första starten går via Inställningar** – Matcher, `renderFolder` (rad 758–792)
   Vad: utan mapp har Matcher knappen "Välj mapp i Inställningar". Man byter vy, trycker "Välj mapp" och går tillbaka. När mappen finns men behöver nytt tillstånd ligger "Ge åtkomst" direkt på Matcher. Nekas åtkomsten händer ingenting synligt.
   Varför: två extra steg i det allra första man gör, och två olika mönster för samma sak (Nielsen 4).
   Riktning: "Välj mapp" direkt på Matcher. En rad som säger vad som hände när åtkomst nekas.

6. **Två ord betyder två saker** – Matcher, Taggar, Spellistor
   Vad: "mapp" är både matchmappen på disken och egna mappar i appen, på samma vy ("Matchmapp", "Läs om mappen", "+ Ny mapp", "Utan mapp"). "Tagg" är både typen ("Mina taggar", "+ Ny tagg") och händelsen i matchen. I Spellistor heter typen "Kategori".
   Varför: Nielsen 4. "Ta bort tagg" kan betyda en händelse eller en hel typ med alla dess händelser.
   Riktning: ett ord per sak. Till exempel "matchmapp" för disken och "grupp" i appen, "taggtyp" eller "kategori" för typen och "tagg" för händelsen.

7. **Sparningen syns inte, och ett sparfel är tyst** – `save` (rad 672), Inställningar → Backup
   Vad: misslyckas sparningen skrivs det bara till konsolen. Varningen "Lagringen fungerar inte här" finns under Om appen längst ner i Inställningar. Backupkortet säger inte när senaste backup gjordes.
   Varför: en genomgången match är en timmes arbete som bara finns i webbläsaren. Nielsen 1 och 9.
   Riktning: visa sparfel direkt där man arbetar, med knapp till backup. Visa "Senaste backup: datum" och påminn efter en taggad match.

## Puts

8. **Videon får inte skärmen** – spelarvyn
   Spalten är högst 1100 px. På 1920×1080 är bilden 1098×618 px med tomt på båda sidor, och ovanför ligger en rubrik på 38 px. Låt videon växa med fönstret och gör rubriken till en rad.

9. **Hovring och fokus** – hela appen
   Knapparna reagerar inte när man pekar på dem (hovringsregler finns bara för listrader och menyval, trots att `DESIGN.md` A4 anger en för sekundära knappar). Fokusramen på flikarna, Ljud och Helskärm är 1 px mörk mot mörk botten, och tidslinjen har ingen alls.

10. **Ritverktygen ligger på bilden** – ritläget
    Verktygsraden och färgvalet täcker högerkanten, ungefär 100 px plus paletten. Det går inte att rita under dem. Lägg dem utanför bilden när fönstret har plats.

11. **Små saker**
    - "Ändra match" sätter inte markören i första fältet, och platshållaren för "Vårt lag" ("1, 2, 3 eller till exempel vit, svart, vinröd") säger inte vad fältet är till för.
    - Texten i tomma listor är 2,8:1 mot kortet, och "Ta bort" i ljust läge 3,9:1 (WCAG 1.4.3 kräver 4,5:1).
    - Ett klipp utan titel heter bara "Klipp" i listan. Visa taggtyp eller tid som namn.

## Fungerar – rör inte
- Importen av backup: den visar vad filen innehåller, föreslår "Slå ihop" och avvisar främmande filer med ett tydligt besked.
- Lägena när något saknas: "Filen saknas" på matchkortet, förklaringen när webbläsaren inte stöds, och "Åtkomst behövs" med knapp.
- Kortkommandona och listan under "?", och att varje knapp har sitt kommando i titeln.
- Att en tagg pausar filmen och att Esc fortsätter den.
- Bildruta för bildruta, hastigheterna och tolkningen av datum och motstånd ur filnamnet.
- Texten om vad synken läser och inte läser ur Teambuilder.

## Den öppna frågan om Inställningar
"Byt mapp" och "Ta bort mappval" visas en gång var, både när åtkomst är beviljad och när den behövs. Jag kunde inte återskapa att de visas dubbelt.

## Inte granskat
- Den riktiga mappväljaren och webbläsarens tillståndsdialog (ersatta i testet).
- Export av klipp och highlight reel till disk, helskärm och följ-spelare-funktionen i ritläget.
- En riktig match på 60 minuter, en riktig Teambuilder-databas och andra webbläsare än Chromium.
- Service workern och stående format.
