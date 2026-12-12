---
description: Katselmoi koko projektin koodin
agent: plan
---

Katselmoi projektin koodi ja raportoi löydökset. Katselmoinnin tulee tarkastella ainakin seuraavia asioita:
Kapselointi, Korkea koheesion aste, Riippuvuuksien vähäisyys, Toisteettomuus, Testattavuus, Selkeys, Yksinkertaisuus. Erityisesti toisteisuutta ja turhia riippuvuuksia tulee ottaa huomioon.
Testien tulee olla kattavat ja laadukkaat.
Sovelluksen tulee olla tietoturvallisuuden kannalta kunnossa. Koodissa ei saa olla kovakoodattuja salaisuuksia ja käyttäjän syöte tulee validoida. Sovelluksen ei tule olla käynnistetty debug=True -asetuksella.
Lisäohjeita:
Katselmoinnin tulee kohdistua koko projektiin, eikä sitä saa rajata viimeisimpiin muutoksiin eli git diffiin.
Kaikista projektin lähdekoodi- ja testitiedostoista tulee muodostaa ensin luettelo, joka tulee käydä läpi.
Sinun pitää tehdä katselmointi itse, etkä saa delegoida katselmointia aliagentille.
Et saa muuttaa tiedostoja katselmoinnin aikana.
Jokainen näkökulma tulee käsitellä omassa osiossaan, ja jos jostain näkökulmasta ei löydy huomautettavaa, se tulee kertoa perusteluineen.
Jokaisesta löydöksestä tulee kertoa tiedosto ja rivit sekä korjausehdotus.
Raportin lopussa tulee luetella kaikki läpikäydyt tiedostot.
