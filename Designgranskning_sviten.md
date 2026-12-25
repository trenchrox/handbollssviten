# Designgranskning av Handbollssviten

Granskad 2026-12-22. Status uppdaterad 2026-12-25.

## Läget

- **Blockerar (7):** alla lösta 2026-12-22 (Tracker 2.9, Teambuilder 2.21, Playbook 2.5, PracticePlanner 2.7, Matchanalys 2.7, Videoanalys 1.26).
- **Skaver (50):** lösta 2026-12-22 (startsidan 2.7, Tracker 2.10, Teambuilder 2.22, Playbook 2.6, PracticePlanner 2.8, Matchanalys 2.8, Videoanalys 1.27). Två är delvis lösta (31 och 67). Fynd 33 är ändrat tillbaka: nivåpricken behålls (Teambuilder 2.23).
- **Utanför listan, Teambuilder 2.23:** lagkorten står i bokstavsordning när appen är låst, så att ordningen inte avslöjar graderingen.
- **Puts (40):** öppna. Några är delvis lösta på vägen, se Status.
- **Trackers jämförelse** (20 skott och 5 procentenheter innan någon utses som bättre) ska inte röras.

## Nästa gång

1. Tio putsfynd: 7, 10, 11, 24, 38, 39, 50, 53, 81 och 95.
2. En ny designgranskning av hela sviten (dator) med fokus på det som ser AI-genererat och generiskt ut. Läs `Designbeslut_och_plan.md` först, så att granskningen inte säger emot det som redan är beslutat.
3. Fynd 6 och 9 (tema och typsnitt) hör till införandet av Outfit och den gemensamma profilen. Fynd 25 väntar på systerappen för matchregistrering.

---

## Granskningen 2026-12-22

2026-12-22. Granskat: startsidan, manualsidan, svitbandet, Tracker 2.8, Teambuilder 2.20, Playbook 2.4, PracticePlanner 2.6, Matchanalys 2.6 och Videoanalys 1.25. Kompendiet och dess systersidor ingår inte.

Skärmar: 1440×900 (dator) och 1180×820 (iPad liggande), mörkt och ljust läge. Tracker är granskad för dator, Videoanalys även i 1920×1080. Stående iPad är överhoppad. Allt är provat i Chromium, inget på en riktig iPad. Ingen kod är ändrad.

Numreringen är löpande genom hela listan. **B** = blockerar, **S** = skaver, **P** = puts.

| Del | B | S | P |
|---|---|---|---|
| Gemensamt för sviten | 0 | 5 | 5 |
| Tracker | 1 | 9 | 6 |
| Teambuilder | 1 | 7 | 7 |
| Playbook | 1 | 6 | 7 |
| PracticePlanner | 2 | 9 | 4 |
| Matchanalys | 1 | 8 | 7 |
| Videoanalys | 1 | 6 | 4 |
| **Summa** | **7** | **50** | **40** |

## De sju som blockerar

| Nr | App | Vad | Riktning |
|---|---|---|---|
| 12 | Tracker | Matcher från en annan enhet går inte att ta in utan att radera allt. Import finns bara på profilskärmen och ersätter hela datan. | Import inne i appen som lägger till matcher och visar vad som kommer in. Bestäm formatet innan systerappen byggs. |
| 28 | Teambuilder | Det öppna nivåfiltret avslöjar den PIN-skyddade spelplatsen. `inSel` (`src/app.js` rad 110) räknar med fördelningen även när appen är låst. | Låst läge filtrerar bara på den öppna serienivån. Bekräfta avsikten först. |
| 43 | Playbook | Osparat arbete försvinner utan fråga när man trycker Öppna, Visa eller Nytt mönster i banken. | Fråga "Spara, kasta eller avbryt", eller lägg utkastet i papperskorgen. |
| 57 | PracticePlanner | Backupen sparar inte säsongen, fast menyn säger "Sparar allt". Export och import i tom webbläsare gav 0 säsonger. | Ta med säsongerna i exporten och slå ihop vid import. |
| 58 | PracticePlanner | På pekskärm flyttar ett svep övningarna i stället för att rulla tidslinjen, och det finns ingen ångra. | Svep rullar, flytt kräver långtryck eller handtag, plus Ångra. |
| 72 | Matchanalys | En felaktigt hittad match går inte att rätta. Rubriken "Spelare:" blev en egen match och står bakom siffrorna. | Varje hittad rubrik ska kunna markeras "inte en match" och döpas om. |
| 88 | Videoanalys | Bilden försvinner när man taggar. Editorn öppnas under spelaren och sidan rullar dit, så 130 px av bilden syns på 1440×900. | Lägg editorn bredvid eller över nederkanten så att den pausade rutan syns hel. |

## Gemensamt för sviten

| Nr | Nivå | Fynd | Var | Riktning | Status |
|---|---|---|---|---|---|
| 1 | S | **Profilen lovar mer än den gör.** Dialogen säger "Det lag du väljer på startsidan är det som visas i verktygen", men apparna visar bara klubbnamnet i bandet. I Tracker syns två identiteter samtidigt: klubben i bandet och Trackers eget lag i menyn. | Startsidan, `profilLead`; svitbandet | Stryk löftet tills lagvalet är byggt, eller bygg kopplingen. | Löst 2026-12-22 |
| 2 | S | **Sex verktyg, sex backuper, ingen överblick.** Bara Matchanalys visar när backupen senast togs. Fynd 20, 55, 77 och 94 är samma sak per app. | Alla appar | Samma rad "Senaste backup: datum" i varje app, och status per verktyg på startsidan. | Löst 2026-12-22 |
| 3 | S | **Dialogerna beter sig olika.** Esc, Enter och fokus fungerar i startsidans profilruta och Teambuilders PIN-ruta, delvis i PracticePlanner och Matchanalys, inte i Tracker, Playbook och övriga Teambuilder. | Fynd 15, 30, 48, 65, 76, 89 | En gemensam regel: fokus i första fältet, Enter sparar, Esc stänger, fokus stannar i dialogen, tomt fält ger besked. | Löst 2026-12-22 |
| 4 | S | **Datorn får inte sitt.** Hovring finns nästan bara i svitbandet. Tracker och Teambuilder stänger av textmarkering på hela sidan. Klickbara kort är `div`ar som Tab hoppar över. | Fynd 15, 18, 35, 48, 96 | Hovring och fokusram på allt klickbart, markerbar text utanför knappar. | Löst 2026-12-22 |
| 5 | S | **Ljust läge har för svag text i fyra appar.** Samma grå och samma guld ger 2,4–3,3:1. Mörkt läge har 2,3–3,5:1 på hjälptext. | Fynd 21, 34, 49, 70 | Rätta färgvärdena en gång och kopiera till alla appar. | Löst 2026-12-22 |
| 6 | P | **Temat följer inte med.** Startsidan är ljus som standard, apparna mörka, och varje app har sin egen knapp. Knappen visar läget ("Mörkt läge" i mörkt läge) i stället för vad den gör. | Alla | Ett gemensamt val, och knapptext som säger vad som händer. | Öppen |
| 7 | P | **Mognadsmärkningen skiljer sig.** Matchanalys är Alpha på startsidan och Beta på manualsidan. Bandet visar ingen märkning. | `index.html` rad 202, `manualer.html` rad 134 | En källa för märkningen. | Öppen |
| 8 | – | ~~Playbooks färg stämmer inte.~~ **Struket 2026-12-22:** felaktigt fynd. `--accent` i Playbook är bollens och markeringarnas gula, appens huvudfärg är grön som på startsidan. | – | – | Struket |
| 9 | P | **Tre typsnittsröster.** Startsidan har systemtypsnitt, apparna Big Shoulders, bandet Outfit. | Alla | Beslutet om Outfit finns redan. Det här är påminnelsen. | Öppen |
| 10 | P | **Startsidan visar fyra av sex verktyg på första skärmen.** Korten är 421×191 px med beskrivning, sidan är 1918 px hög och texten om barn och personuppgifter ligger sist. | `index.html` | Tätare kort när profilen finns, så att alla verktyg och materialet ryms. | Öppen |
| 11 | P | **Texterna talar till en pekskärm.** "Tryck", "långtryck" och "kom igång" står även på dator. | Fynd 25, 39 | "Välj" och "klicka eller tryck" där det behövs. | Öppen |

## Tracker (dator)

| Nr | Nivå | Fynd | Var | Riktning | Status |
|---|---|---|---|---|---|
| 12 | B | Matcher från en annan enhet går inte att ta in utan att radera allt. | `importBackup` rad 3178, anropas bara från rad 3357 | Se tabellen överst. | Löst 2026-12-22 |
| 13 | S | En färdig match öppnas som en avstängd registreringsvy. Skottlistan ligger i en 450 px dialog och procent per zon bara i PDF:en. | `openMatch` rad 1910 | Låsta matcher öppnas som en matchrapport på en sida. | Löst 2026-12-22 |
| 14 | S | Efterrapporten följer inte pappersmallen. Mallen har summor per zon, appen vill ha varje skott för sig (70 klick för 35 skott). | Ny match → Efterrapport | Formulär med nio zoner och tre sifferfält var. | Löst 2026-12-22 |
| 15 | S | Kort är `div`ar, dialoger saknar Esc, Enter och fokus, tomt namn ger ingen reaktion, en enda hovringsregel. | Listor, `modal` rad 3223 | Riktiga knappar, hovring, gemensam dialogfunktion. | Löst 2026-12-22 |
| 16 | S | Samma färger betyder fyra saker, och förklaringen under heatmapen stämmer inte med någon. | Rad 938, 2809, 2973, 2125 | Neonskalan bara för räddningsprocent. Antal i enfärgad skala. | Löst 2026-12-22 |
| 17 | S | Jämförelsen utser en vinnare på två procentenheter och färgar färre skott som bättre. Inga filter. | `cmpRow` rad 3054 | Tröskel, antal bredvid procent, samma filter som målvaktssidan. | Löst 2026-12-22 |
| 18 | S | Ingenting går att markera eller kopiera. | Rad 75 | Markerbar text utanför knappar. | Löst 2026-12-22 |
| 19 | S | Det tomma läget pekar fel: "tryck på profilkortet" öppnar Mina lag, målvakter läggs till under pennan. | Rad 900 | Knappen "Lägg till målvakt" på Målvakter-sidan. | Löst 2026-12-22 |
| 20 | S | Ingen uppgift om senaste backup. Mätaren visar "76 KB / 10240.1 MB". | Rad 723 | "Senaste backup: datum". | Löst 2026-12-22 |
| 21 | S | Ljust läge: metadata 2,5:1, guld 2,8–3,3:1, lagens initialer 1,4–1,9:1. Sekundära knappar saknar kant. | Ljust tema | Mörkare grå och guld, kant på knapparna. | Löst 2026-12-22 |
| 22 | P | Bredden används ojämnt: allt stannar vid 1100 px, heatmapen är 400 px på en sida och 1100×720 px på en annan. | Rad 130 | Fast heatmapstorlek med siffror bredvid. | Öppen |
| 23 | P | Skärmen visar mindre än PDF:en. "Utveckling per match" finns bara i exporten, siffror går inte att klicka på. | Målvaktens sida | Visa utvecklingen på skärmen. | Öppen |
| 24 | P | Listor utan ordning: matcher i skapandeordning, skottlägen osorterade. | `renderComp` | Sortera på datum respektive plan eller procent. | Öppen |
| 25 | P | Texterna talar till en iPad: "Filer", "Safari", halva hjälpen om liveregistrering. | Rad 3120, hjälpvyn | Skriv om för dator när systerappen finns. | Öppen |
| 26 | P | Menyn: "Ladda ner mall" bland vyerna, "Nollställ allt" mellan backup och tema, raden längst ner visar fel sammanhang. | Sidomenyn | Gruppera vyer och handlingar. | Öppen |
| 27 | P | Små saker: heatmapen säger inte från vilket håll målet ses, "Skott" heter "Skott på mål" i PDF:en, ensam Assist-ruta, två ikonspråk, 10 px bråk, bilder utan `alt`. | Flera | – | Öppen |

## Teambuilder

| Nr | Nivå | Fynd | Var | Riktning | Status |
|---|---|---|---|---|---|
| 28 | B | Det öppna nivåfiltret avslöjar spelplatsen. | `inSel`, `src/app.js` rad 110 | Se tabellen överst. | Löst 2026-12-22 |
| 29 | S | Utan PIN ligger gradering, försvar och spelplats öppet i spelardialogen, medan fliken Nivåer kräver PIN. | Rad 1518 | Samma regel på båda ställen. | Löst 2026-12-22 |
| 30 | S | Dialogerna saknar Esc, Enter och fokus (utom PIN-rutan). | `modal` rad 672 | Lägg beteendet i den gemensamma funktionen. | Löst 2026-12-22 |
| 31 | S | Ny spelare och Nytt tillfälle är trängre än skärmen: 460 px bred dialog med 1136 px innehåll, så Skapa och Spara ligger under kanten. | `uttagOccForm` rad 2358 | Fast knapprad i nederkant, lagen som tabellrader i bredare dialog. | Delvis: knappraden fast, spelardialogen fortfarande 460 px |
| 32 | S | Viktiga besked försvinner efter 2,2 sekunder ("5 platser går inte att fylla"). | `toast` rad 660, 2570 | Fast rad överst i tillfället. | Löst 2026-12-22 |
| 33 | S | Svart, vit och vinröd betyder både serienivå (prickar) och träningsgrupp. | Träningsgrupper, Cup | Nivån som siffra, färgen tillhör västen. | Ändrat tillbaka 2026-12-22: nivåpricken (svart, vit, vinröd) behålls, på tränarens beslut |
| 34 | S | Kontrast: vit på blå knapp 3,65:1, hjälptext 2,3–3,5:1 i mörkt och 2,4–2,8:1 i ljust. | `src/style.css` rad 17, 45 | Mörkare blå, starkare grå. | Löst 2026-12-22 |
| 35 | S | Textmarkering avstängd, tre hovringsregler, spelarbrickor flyttas bara med drag, låsning kräver långtryck. | `style.css` rad 60 | Markerbara listor, flytt och låsning via dialog. | Löst 2026-12-22 |
| 36 | P | Nivåfliken är en lång rulle: cirka 190 px per spelare, 9000 px för 48. | Nivåer | Tät tabell, en rad per spelare. | Öppen |
| 37 | P | Cupens verktygsrad har åtta lika tunga knappar. | Cup | Gruppera ändra, dela och ta bort. | Öppen |
| 38 | P | "Skapa träningsgrupper" är avstängd utan förklaring. | Träning | Skriv orsaken vid knappen. | Öppen |
| 39 | P | Språk: "1 matcher", avklippt "Tillfäll…", "Kom igång", "Långtryck" på dator. | Flera | – | Öppen |
| 40 | P | Långa namn klipps fast det finns tom yta på 1440 px. | Listor | Låt namnkolumnen växa. | Öppen |
| 41 | P | Träningsutskriften använder en tredjedel av sidan och markerar inte målvakter (nära smak). | Utskrift | – | Öppen |
| 42 | P | Rörelse går inte att stänga av. | CSS | `prefers-reduced-motion`. | Öppen |

## Playbook

| Nr | Nivå | Fynd | Var | Riktning | Status |
|---|---|---|---|---|---|
| 43 | B | Osparat arbete försvinner utan fråga. | Rad 1800–1821 | Se tabellen överst. | Löst 2026-12-22 |
| 44 | S | Raden för vald bana är trasig: stegknapparna staplas, raden blir 273 px och planen krymper från 644 till 371 px på iPad. | `#pathBar` rad 456–464 | Stegknapparna på en rad ovanpå planens överkant. | Löst 2026-12-22 |
| 45 | S | Appen säger inte vilket mönster du arbetar i eller om det är sparat. Rensa följt av Ångra tappar namnet, så nästa Spara ger en dubblett. | Ritytan | Namnet fast i verktygsraden med "osparat" bredvid. | Löst 2026-12-22 |
| 46 | S | Verktygsraden tar två rader (112 px), tre i inbäddat läge, medan 250 px står tomt på var sida om planen. | `.toolbar` rad 414–454 | Flytta Visa, Försvar och hastighet till sidopanelen. | Löst 2026-12-22 |
| 47 | S | Små tryckytor på iPad: stegknappar 27–30 × 36 px, bollen 23 px. | Rad 1006, 1228 | Minst 44 px och större träffyta runt bollen. | Löst 2026-12-22 |
| 48 | S | Tangentbordet gör nästan ingenting: Ctrl+Z, Delete och Esc fungerar inte på ritytan, Enter sparar inte. Ingen hovring. | Rad 1652–1655 | De fem genvägarna och hovring. | Löst 2026-12-22 |
| 49 | S | Ljust läge: etiketter 2,5–2,8:1, "Boll" 2,7:1. Mörkt läge 2,8:1 på 10,5 px etiketter. | Ljust tema | Mörkare färger, etiketter minst 12 px. | Löst 2026-12-22 |
| 50 | P | "Play" och "Reset" bland svenska ord, "Normal" säger inte att det är hastighet, "Visa" betyder två saker. | Verktygsraden | Svenska rakt igenom. | Öppen |
| 51 | P | Meddelanderutan täcker planen efter varje ritad bana. | `.toast` rad 339 | Lägg den utanför planen. | Öppen |
| 52 | P | Bankens kort är 356×568 px, en och en halv rad per skärm. | Bank | Beskär miniatyren, visa fler. | Öppen |
| 53 | P | Radera frågar fast det finns papperskorg. | Rad 1836 | Radera direkt med Ångra. | Öppen |
| 54 | P | Inbäddat läge: "Klar" mitt i raden, titel med fast bredd, Avbryt med webbläsarens egen ruta. | Rad 2049 | Avbryt och Klar ihop i ena kanten. | Öppen |
| 55 | P | Inställningar blandar fyra ämnen och saknar uppgift om senaste export. | Inställningar | "Senast exporterad: datum". | Delvis: "Senast exporterad" finns sedan Playbook 2.6 |
| 56 | P | Små saker: två tryck på samma bricka ger dubblett på samma plats, "MV" i båda grupperna, blandade ikoner. | Ritytan | – | Öppen |

## PracticePlanner

| Nr | Nivå | Fynd | Var | Riktning | Status |
|---|---|---|---|---|---|
| 57 | B | Backupen sparar inte säsongen men säger "Sparar allt". | Rad 247, 782–783 | Se tabellen överst. | Löst 2026-12-22 |
| 58 | B | På pekskärm flyttar ett svep övningarna i stället för att rulla. | `.blk` rad 123, 500–547 | Se tabellen överst. | Löst 2026-12-22 |
| 59 | S | För långt pass slår sönder rubrikraden: spårrubrikerna växer från 55 till 155 px och täcker tidslinjen. | Rad 109, 439–441 | Fast rubrikhöjd, markera blocken efter passets slut. | Löst 2026-12-22 |
| 60 | S | Minuter från noll i stället för klockslag, även i utskriften. | Rad 444, 472, 818 | Klockslag när starttid finns. | Löst 2026-12-22 |
| 61 | S | Varje pass byggs från noll. 103 träningar i en säsong och inget sätt att kopiera. | Översikt, planvy | "Utgå från förra passet". | Löst 2026-12-22 |
| 62 | S | Klubbens hallar är hårdkodade (Victoria, Tuna, Hedda) i demopass, formulär och val. | Rad 328, 710, 716, 922–924 | Hämta ur säsongens dagar. | Löst 2026-12-22 |
| 63 | S | "Nytt pass", menyns enda färgade knapp, skapar ett löst pass som inte syns i översikten. | Rad 238 | Primär handling "Planera nästa träning". | Löst 2026-12-22 |
| 64 | S | Ingen ångra. Block tas bort direkt, pass med webbläsarens egen ruta, bildtext via `prompt()`. | Rad 430, 644, 699 | Ångra, och "Ta bort passet" inne i "Ändra passet". | Löst 2026-12-22 |
| 65 | S | Dolda handgrepp på dator: klick gör inget, dubbelklick öppnar, Enter lägger till, Alt vid släpp. Enter sparar inte i dialoger. | Rad 363–387, 428 | Klick öppnar förklaringen med "Lägg till i passet". | Löst 2026-12-22 |
| 66 | S | Översikten börjar i augusti. Aktuell vecka låg 1434 px ner, passerade pass har 2,2–2,7:1. | Rad 867–898 | Öppna vid aktuell vecka. | Löst 2026-12-22 |
| 67 | S | Små tryckytor: filter 40×25, plus och minus 34×30, längdhandtag 9 px. | Planvyn | Större mål, plus och minus som huvudväg. | Delvis: längdhandtaget 22 px på övningar under 15 min |
| 68 | P | Utskriften saknar "Tänk på", bilder, planbilder och varning för långt pass. | Rad 810–824 | Ta med det som finns på skärmen. | Öppen |
| 69 | P | 88 Tab-stopp före tidslinjen, okopplade etiketter i träningsdagsraderna. | Rad 906–916 | Hoppa-länk och kopplade etiketter. | Öppen |
| 70 | P | Kontrast: blockens översta rad 3,9:1, "Nytt pass" 4,0:1 i ljust. | Planvyn | – | Troligen löst i PracticePlanner 2.8, mät om |
| 71 | P | Små saker: "Ta bort passet" radbryts, Alt-tipset visas på iPad. | Flera | – | Delvis: Alt-tipset borta i 2.8 |

## Matchanalys

Granskad utan språkmodellen (bara regelbaserade förslag).

| Nr | Nivå | Fynd | Var | Riktning | Status |
|---|---|---|---|---|---|
| 72 | B | En felaktigt hittad match går inte att rätta. | `src/ny.js` rad 67–93 | Se tabellen överst. | Löst 2026-12-22 |
| 73 | S | Kvittensen efter "Dela upp" hamnar under skärmkanten (y=871 av 900). | `src/ny.js` rad 163–178 | Visa resultatet där formuläret var, eller gå till Granska. | Löst 2026-12-22 |
| 74 | S | Modellvarningen och backup-påminnelsen tar höjd. På iPad hamnar "Bekräfta → nästa" under kanten, och modellraden återkommer vid varje start. | `src/app.js` rad 66–100 | Statusrad i menyn, "Dölj" som gäller tills vidare, fast bekräfta-knapp. | Löst 2026-12-22 |
| 75 | S | Granskningen har ingen tangentbordsväg. 14 meningar tog 23 klick. | `src/granska.js` | B/S/K för utfall, 1–3 för grad, Enter för bekräfta. | Löst 2026-12-22 |
| 76 | S | Bekräfta- och meddelanderutorna får inget fokus och svarar inte på Esc eller Enter, medan övriga dialoger gör det. | `src/ui.js` rad 43–52, 103–110 | En gemensam dialoggrund. | Löst 2026-12-22 |
| 77 | S | Backup-exporten ger ingen kvittens. "Senaste backup: Aldrig" står kvar tills man byter vy. | `src/backup.js` rad 28–33 | Uppdatera direkt och visa filnamnet. | Löst 2026-12-22 |
| 78 | S | Första rapporten kräver säsong och nivå, och felet kommer först vid "Dela upp". | Ny rapport | Gör nivån valfri och ta den ur rubrikerna. | Löst 2026-12-22 |
| 79 | S | Överblicken väger inte underlaget. Ett område nämnt en gång står som återkommande behov, och samma område stod överst i både behov och styrkor. | `src/overblick.js` | Skilj "nämnt en gång" från återkommande. | Löst 2026-12-22 |
| 80 | S | Små tryckytor på iPad: meningar 26 px höga kant i kant, radknappar 36 px, pennan 30 px. | Granska | Mer luft, 48 px segment. | Löst 2026-12-22 |
| 81 | P | Två namn: "Match Summary" i fliktitel, filnamn och fel, "MATCHANALYS" i bandet. | Flera | Välj ett. | Öppen |
| 82 | P | "Avvisa" är tvetydig, och 5 av 14 meningar krävde ett extra klick på "Annat". | Granska | Öppna listan direkt. | Delvis: områdeslistan öppnas direkt sedan Matchanalys 2.8 |
| 83 | P | Fyra likadana nyckeltalsrutor där bara en går att trycka på. | Överblick | En textrad. | Öppen |
| 84 | P | Värmekartan med få helger: kolumnen ligger 800 px från områdesnamnet. | Överblick | Håll ihop namn och celler. | Öppen |
| 85 | P | Inställningar visar lag-ID, modellrevision och databas före fokusområden och backup. | Inställningar | Det tekniska sist. | Öppen |
| 86 | P | Svag text: profilrollen 2,8:1, versionen 1,9:1. | Menyn | – | Öppen |
| 87 | P | Backuptexten nämner inte att spelarrader med förnamn följer med. | Backup | Säg det där filen skapas. | Öppen |

## Videoanalys

Mappväljaren gick inte att öppna i testmiljön, så appen är provad med en 40 sekunders testfilm.

| Nr | Nivå | Fynd | Var | Riktning | Status |
|---|---|---|---|---|---|
| 88 | B | Bilden försvinner när man taggar. | `openEditor` rad 1661–1668 | Se tabellen överst. | Löst 2026-12-22 |
| 89 | S | "Klar (Enter)" fungerar inte, och en filtrerad spelare måste klickas med musen. | Rad 1677–1724, 2855–2896 | Enter väljer träffen, Enter igen stänger. | Löst 2026-12-22 |
| 90 | S | Det går inte att hoppa några sekunder. Pilarna flyttar en bildruta, J och L gör ingenting. | `stepFrames` rad 1421 | Hopp på 5 sekunder med tangent och knapp. | Löst 2026-12-22 |
| 91 | S | Markeringarna på tidslinjen är 3×10 px och går inte att klicka på. | `#ticks` rad 1577 | Större, klickbara, med typ och tid vid hovring. | Löst 2026-12-22 |
| 92 | S | Första starten går via Inställningar, och nekad åtkomst ger ingen återkoppling. | Rad 758–792 | "Välj mapp" direkt på Matcher. | Löst 2026-12-22 |
| 93 | S | "Mapp" är både disken och appens egna grupper. "Tagg" är både typen och händelsen. | Matcher, Taggar, Spellistor | Ett ord per sak. | Löst 2026-12-22 |
| 94 | S | Sparfel skrivs bara till konsolen, och backupdatum saknas. | `save` rad 672 | Visa felet där man arbetar. | Löst 2026-12-22 |
| 95 | P | Videon stannar vid 1100 px. På 1920×1080 är 285 px tomt på var sida. | Spelarvyn | Låt videon växa med fönstret. | Öppen |
| 96 | P | Knappar saknar hovring, fokusramen är osynlig på flikarna. | Hela appen | Enligt `DESIGN.md` A4. | Öppen |
| 97 | P | Ritverktygen ligger på bilden. | Ritläget | Utanför bilden när det finns plats. | Öppen |
| 98 | P | Små saker: fokus sätts inte i första fältet, tomtext 2,8:1, klipp utan titel heter bara "Klipp". | Flera | – | Delvis: fokus i första fältet löst i Videoanalys 1.27 |

Den öppna frågan om dubbla "Byt mapp" och "Ta bort mappval": de visas en gång var. Dubbleringen gick inte att återskapa.

## Fungerar – rör inte

- **Tracker:** heatmapen med procent och antal, tiominutersöversikten, PDF-exporten, bekräftelserna som säger vad som försvinner.
- **Teambuilder:** importen med "Slå ihop" eller "Ersätt allt", utskrifterna utan bedömningar, uttagningsvyn, PIN-rutan.
- **Playbook:** själva ritandet, bantypernas färger, visningsläget, papperskorgen, det inbäddade lägets avskildhet.
- **PracticePlanner:** tidslinjen med spår, plusknappen som väljer rätt spår, krockmarkeringen, "Nästa träningar".
- **Matchanalys:** Granska-vyns grundform, spärren för hälsouppgifter, lagobservationen utan namn, siffror som öppnar meningarna bakom, importen.
- **Videoanalys:** backupimporten, lägena när något saknas, kortkommandolistan, att en tagg pausar filmen.
- **Startsidan:** profilrutan (fokus, Enter, tydliga fel) och texten om barn och personuppgifter.

## Inte granskat

- Riktig iPad, Safari, installerad app och stående format, för alla appar.
- Tracker: liveregistreringen på iPad (flyttas till systerappen).
- Teambuilder: spelarsamtalen bortom frågebyggaren, laguppställning i cup, granskningsfilen.
- Playbook: drag av brickor med finger, flödet hela vägen in i PracticePlanner.
- PracticePlanner: att rita och spara en planbild, import från en riktig Teambuilder-fil.
- Matchanalys: förslag med språkmodellen, "Möjligt nytt område", Jämför säsonger med två säsonger.
- Videoanalys: den riktiga mappväljaren, export av klipp till disk, en hel match på 60 minuter.
- Utskrift på papper och service workers.

Granskningarna per app, med Vad, Varför och Riktning för varje fynd, ligger i `designgranskning/`. Trackers granskning gjordes i chatten och finns bara som raderna ovan.
