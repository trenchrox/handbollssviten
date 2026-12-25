# Designgranskning: PracticePlanner 2.6

Granskad fil: `/home/user/practiceplanner/practiceplanner.html`. Körd i Chromium via lokal server, 1440×900 (mus och tangentbord) och 1180×820 (pekskärm), mörkt och ljust läge, tomt läge och med en säsong på 103 träningar. Stående iPad är inte granskad.

## Funktionsporträtt
En tränare som planerar veckans träningar för en ungdomsgrupp, hemma vid datorn eller på iPad i soffan (antagande), och som sedan har passet med sig till hallen på papper eller iPad. Används varje vecka under säsongen, två till tre pass åt gången. Huvudhandlingen är att fylla ett pass på 90 minuter med övningar ur banken, fördelade på nivåer, planer och målvakter, så att tiden går ihop. Därefter att skriva ut eller visa passet. På spel står planeringen för en hel säsong, som bara finns i webbläsarens `localStorage`.

## Helhetsintryck
Tidslinjen med spår är rätt form för uppgiften: man ser direkt om tiden går ihop, och plusknappen lägger övningen sist i rätt spår. Det som brister ligger runt omkring. Backupen sparar inte säsongen fast knappen säger "allt". På pekskärm flyttar ett svep övningarna i stället för att rulla. Och appen bär spår av en klubb (Victoria, Tuna, Hedda) på ställen där andra användare inte kan ändra dem. Viktigast är backupen, eftersom den avgör om en säsongs arbete överlever ett datorbyte.

## Blockerar

1. **Backupen sparar inte säsongen, men säger "Sparar allt"** – menyn, rad 247 och 249, exporten rad 782–783
   Vad: exportfilen innehåller egna övningar, pass, grupper och planbilder. Säsongen (period, träningsdagar, uppehåll) och temat följer inte med. Provat: export, import i en tom webbläsare ger 0 säsonger. Översikten visar då "Välkommen – starta en säsong", och en nyskapad säsong får nya dag-ID:n, så de importerade passen kopplas inte till sina datum.
   Varför: knappen lovar "Sparar allt som en fil" och sidfoten säger att backupen är sättet att flytta till en annan dator. Offline-appar ska gå att lita på (grundregel: sparstatus och återställning).
   Riktning: ta med `seasons` och aktuell säsong i exporten och slå ihop dem vid import, så att översikten ser likadan ut efter en återställning. Texten "Sparar allt" kan då stå kvar.

2. **På pekskärm flyttar ett svep övningarna i stället för att rulla** – tidslinjen, `.blk` rad 123 (`touch-action:none`) och rad 500–547
   Vad: på 1180×820 är passet 886 px högt i ett fönster på 608 px, så man måste rulla. Blocken fyller hela spårets bredd. Ett svep uppåt på ett block rullade inte tidslinjen (0 → 0) utan flyttade övningen från 40 till 20 minuter och skapade en krock. Enda rullbara ytan är linjalen på 46 px och tomma delar av spåren. Det finns ingen ångra.
   Varför: användaren gör fel utan att mena det, och måste själv lista ut vad som flyttades (Nielsen 3 och 5).
   Riktning: på pekskärm ska ett svep rulla. Flytt kräver ett tydligt grepp, till exempel långtryck eller ett handtag på blocket. Lägg till Ångra för senaste ändringen.

## Skaver

3. **När passet blir för långt går rubrikraden sönder** – spårrubrikerna, rad 109 och 439–441
   Vad: när ett spår har mer än passets längd växer alla spårrubriker från 55 till 155 px, varningen "120 av 90 min planerade – för långt" hamnar indragen mitt i en tom svart yta, och den klistrade rubriken täcker en dryg åttondel av tidslinjen. Övningar efter 90 minuter ritas som vanligt nedanför den streckade linjen.
   Varför: just felläget ska vara tydligast (princip 6). Här blir det rörigast.
   Riktning: rubrikraden ska ha samma höjd oavsett. Markera i stället det som ligger efter passets slut, till exempel med röd ton på de blocken och hur många minuter som ska bort.

4. **Tidslinjen räknar minuter från noll, inte klockslag** – linjalen rad 444, blocken rad 472, utskriften rad 818
   Vad: passet vet att det börjar 17:30, men linjalen visar 0–90 och blocken "40–55". I hallen tittar tränaren på klockan och behöver räkna om varje gång.
   Varför: Nielsen 2, användarens språk. Utskriften används under tidspress.
   Riktning: visa klockslag när passet har en starttid ("18:10–18:25, 15 min"), minuter från noll bara när tiden saknas. Samma i utskriften.

5. **Varje pass byggs från noll** – översikten och planvyn
   Vad: säsongen i testet har 103 träningar. Det finns inget sätt att utgå från ett tidigare pass. Uppvärmning, fys och vattenpaus läggs in på nytt varje gång, övning för övning.
   Varför: huvudhandlingen upprepas 100 gånger per säsong (Nielsen 7).
   Riktning: "Utgå från förra passet" (samma dag förra veckan) när ett tomt pass öppnas, och möjlighet att kopiera ett valfritt pass.

6. **Klubbens egna hallar sitter fast i appen** – rad 328, 710, 716, 922–924
   Vad: första gången finns redan ett pass, "Victoria tis – nr 1", med övningar. Säsongsformuläret är förifyllt med Victoria, Tuna och Hedda. I "Nytt pass" och "Ändra passet" är "Grupp och dag" en lista med just de tre plus "Annat", oavsett vilka dagar säsongen har. Demopasset ligger kvar i passlistan och får samma namn som säsongens första tisdagspass.
   Varför: påhittad eller främmande exempeldata i en färdig app (slop-katalogen, tillstånd och data). En tränare i en annan klubb kan inte välja sin egen hall.
   Riktning: hämta listan ur säsongens träningsdagar. Ta bort demopasset, eller märk det "Exempel" och låt det försvinna när säsongen startas.

7. **Den mest framträdande knappen leder bort från säsongen** – "Nytt pass" i menyn, rad 238
   Vad: "Nytt pass" är menyns enda färgade knapp. Den skapar ett löst pass som inte syns i översikten. Den tänkta vägen är att klicka på en träning i översikten.
   Varför: en huvudhandling per vy, placerad där flödet går (princip 3). Två vägar ger två sorters pass.
   Riktning: låt den primära handlingen vara "Planera nästa träning". Lösa pass (cup, extraträning) blir en sekundär knapp.

8. **Ingen ångra, och borttagning är olika skyddad** – rad 430 och 699
   Vad: "Ta bort från passet" tar bort direkt. "Ta bort passet" frågar med webbläsarens egen ruta, "Ta bort Victoria tis – nr 19?", utan att säga vad som försvinner. Den röda knappen ligger alltid bredvid "Ändra passet". Bildtexten till en planbild frågas med `prompt()` (rad 644).
   Varför: Nielsen 3. Ångra är bättre än bekräfta.
   Riktning: en Ångra-knapp efter flytt, ändrad längd och borttagning. Flytta "Ta bort passet" in i "Ändra passet".

9. **Handgreppen i banken måste man känna till** – övningsbanken på dator, rad 363–387 och hjälptexten rad 428
   Vad: ett klick på en övning gör ingenting. Dubbelklick öppnar förklaringen, Enter lägger till, mellanslag öppnar, Alt när man släpper lägger över alla spår. Det står i en fast hjälptext på två rader överst och i en hovringsruta. Dialogen från banken saknar "Lägg till i passet". Block går inte att flytta eller ta bort med tangentbordet. I dialogerna sparar inte Enter, och tomt namn i "Ny övning" ger ingen förklaring.
   Varför: Nielsen 6 och 10: förklaringar i stället för tydlighet.
   Riktning: klick öppnar förklaringen på alla enheter, med knappen "Lägg till i passet" i den. Visa plusknappen även på dator. "Alla spår" som val när man lägger till. Då kan hjälptexten tas bort.

10. **Översikten börjar i augusti** – rad 867–898, `.day.past` rad 70
    Vad: listan öppnas alltid överst. I oktober ligger aktuell vecka 1 434 px ner. Passerade träningar tonas till 55 % och hamnar på 2,2–2,7:1 i kontrast. Av fyra nyckeltal säger tre samma sak (103, 0, 103).
    Varför: det man vill se är nu och framåt, och ibland vad man gjorde förra veckan (WCAG 1.4.3 för de tonade).
    Riktning: öppna vid aktuell vecka, med äldre veckor ovanför. Behåll full kontrast och markera passerat på annat sätt. Ersätt nyckeltalen med en rad, "12 av 48 kommande träningar planerade".

11. **Små tryckytor på pekskärm** – planvyn, 1180×820
    Vad: filterknapparna är 40×25 px, knapparna i rubriken 36 px höga, minus och plus i övningsdialogen 34×30 px, och handtaget för att ändra längd är 9 px högt.
    Varför: minst 44×44 px för finger.
    Riktning: större filter och knappar när skärmen saknar hovring, och låt minus och plus vara det normala sättet att ändra längd på pekskärm.

## Puts

12. **Utskriften är magrare än skärmen** – `buildPrint`, rad 810–824. Bara "Så gör ni" och målvakten skrivs ut. "Tänk på", bilder och planbilder saknas, liksom varningen när passet är för långt. Meddelanderutan längst ner döljs inte i utskriften (rad 185–192).

13. **Tangentbordsvägen till tidslinjen går genom 88 övningar** – varje övning i banken är ett Tab-stopp. Etiketterna i träningsdagarnas rader (rad 906–916) är inte kopplade till sina fält.

14. **Kontrast** – blockens översta rad ("Övning 1: 30 min") har 3,96:1 i mörkt och 3,87:1 i ljust läge, 11,5 px. "Nytt pass" har 4,0:1 i ljust läge.

15. **Småsaker** – "Ta bort passet" bryts till egen rad när undertexten är lång. Temaknappen visar läget, inte vad den gör. Alt-tipset visas även på iPad.

## Fungerar – rör inte
- Tidslinjen med ett spår per nivå, plan och målvakter, och raden "70 av 90 min planerade".
- Plusknappen och Enter lägger övningen sist i rätt spår, och målvaktsövningar hamnar i målvaktsspåret.
- Förlängning knuffar efterföljande övningar, och krockar får röd ram.
- "Nästa träningar" överst i översikten, och statusfärgerna Planerad, Påbörjad och Inte planerad med text bredvid.
- Felmeddelandet vid fel datum: "Kontrollera datumen – sista träningen måste komma efter den första."
- Övningsdialogen med steg, bild och minus och plus för längden.
- Ritverktyget från Playbook öppnades och stängdes utan problem.
- Synlig fokusram på allt, Esc stänger dialogerna, och ljust läge håller ihop.

## Inte granskat
- Stående iPad, och en riktig iPad med Safari. Pekskärmen är emulerad.
- Drag och släpp från banken med finger (bara plusknappen provad på pekskärm).
- Att rita och spara en planbild. Ritverktyget öppnades, Avbryt provades.
- Import av träningsgrupper från en riktig Teambuilder-fil.
- Utskrift på papper. Bara skärmrendering i utskriftsläge.
