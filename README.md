# Looproute

Een kleine webapp die bezorgers en bezoekers laat zien hoe ze naar de juiste
voordeur lopen in een wooncomplex waar de route lastig te vinden is.

De bezoeker kiest vanaf welke kant hij of zij komt en ziet dan de route op de kaart,
met genummerde loopstappen eronder. De app schakelt automatisch naar Engels als de
browser niet op Nederlands staat.

## Bestanden

| Bestand | Inhoud |
| --- | --- |
| `index.html` | De hele app (kaart, weergave en bewerkmodus) |
| `routes.js` | De routes, de loopstappen en de plek van de huismarker |
| `server.py`, `compose.yaml`, `Dockerfile` | Alleen om lokaal te draaien en routes op te slaan |

Er is geen buildstap. De kaart gebruikt [Leaflet](https://leafletjs.com) met
OpenStreetMap als kaartlaag en de luchtfoto van PDOK als tweede laag.

## Routes aanpassen

1. Open de app met `?edit` achter het adres.
2. Sleep de rode huismarker naar de voordeur.
3. Kies een route of klik op **+ Nieuwe route**, en klik de punten op de kaart aan,
   van startpunt tot deur. Sleep een punt om het te verplaatsen, klik erop om het
   te verwijderen.
4. Vul de naam en de loopstappen in (één stap per regel, Nederlands en Engels).
   Vink ook de vervoermiddelen aan waarvoor de route geldt (lopend, auto,
   fiets/scooter; meerdere mogelijk); die bepalen het icoontje en het filter. Een eigen emoji invullen kan ook.
5. Zet de routes met **↑ Omhoog** en **↓ Omlaag** in de gewenste volgorde.
6. Stel onderaan bij **Autoroutes open** in tussen welke tijden auto's naar binnen
   kunnen. Bezoekers zien die tijden bij de autoroutes, met een waarschuwing als
   het op dat moment gesloten is.
7. Klik op **Opslaan in routes.js**. Lokaal (zie hieronder) wordt `routes.js`
   direct bijgewerkt; online wordt het bestand gedownload en vervang je het zelf.
8. Commit en push `routes.js` om de wijziging te publiceren.

Tussentijdse wijzigingen worden alleen in de eigen browser bewaard. Staat daar nog
een oud concept, dan laadt **Concept wissen** de inhoud van `routes.js` opnieuw in.

## Lokaal draaien

```sh
docker compose up -d
```

De app staat dan op <http://localhost:8000>. De projectmap is live gekoppeld en
`server.py` schrijft opgeslagen routes direct naar `routes.js`. Zonder Docker kan
het ook: `python3 server.py`. Stoppen kan met
`docker compose down`.

## Publiceren

De app draait op GitHub Pages: elke push naar `main` werkt de site bij. Https is
nodig voor de knop **Toon mijn locatie**.

## Handige links

- `?route=<id>` opent direct één route (het id staat in `routes.js`).
- `?lang=nl` of `?lang=en` forceert de taal.
