# Design: mockuper

Arbetsmaterial till designbesluten i `../Designbeslut_och_plan.md`. Inget av det här används av apparna, och inget införs förrän beslutet införs. Allt är påhittad exempeldata, inga riktiga namn eller bilder på barn.

## `brand/`
Namnskyltar och sidomeny i ljust och mörkt läge för alla fem apparna (Outfit 700, tvåfärgade namn som GOALKEEPER|TRACKER, klubbmärke, lagval).
- `brand3.png` och `brand3.html` är senaste varianten (2026-12-01). `brand.*` och `brand2.*` är äldre.
- `sh*.cjs` tar skärmbilden ur HTML-filen (Playwright).

## `mockups/`
Hela appar i nya designen (grafit och papper, amber, neon-värmekarta, namnskylt).
- `mock_D.png` är översikten, `trk_D`, `pp_D` och `hub_D` är Tracker, PracticePlanner och startsidan (png och html). D är den senaste omgången (2026-11-30).
- `bygg.py` bygger HTML-filerna ur de nuvarande apparna, `shot_d.cjs` tar skärmbilderna.
- `tracker_med_band2.png` och `playbook_med_band2.png`: bandet överst med brand3-typsnitt (införd 2026-12-03, se `svitband.js` i repots rot).
