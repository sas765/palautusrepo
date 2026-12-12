---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---
1. Käynnistä sovellus komennolla uv run python src/index.py. Sovellus käynnistyy osoitteeseen http://127.0.0.1:8000
2. Tee testaus selaimella Playwright MCP:n avulla
3. Testaa ainakin kukin pelimoodi, pelin päättyminen kahden voiton johtoon ja virheellinen syöte. Näiden ohella voit testata myös muita asioita.
4. Raportoi tulokset listana testatuista tilanteista ja niiden lopputuloksista
