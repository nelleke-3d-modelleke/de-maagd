# Theater De Maagd, Bergen op Zoom – FreeCAD-model

![de-maagd](renders/grote_markt.png)


Voormalige H. Maagdkerk (1824-1829, geveltorentje 1846, theater sinds 1990), Grote Markt 32, rijksmonument 9127. Alleen de buitenkant.

- `model/De_Maagd.FCStd` – model in mm. x = langs de voorgevel, y = naar het koor, z = 0 = bordes voor de deuren (NAP + 10,6 m).
- `scripts/bouw.sh` bouwt het model (FreeCAD moet draaien), `inkleuren.py` in de FreeCAD-console geeft kleuren, `renders.sh` maakt alle beelden, `controle_hoogte.py lokaal` vergelijkt met de laser.
- `referentie/` – foto's (Wikimedia Commons / RCE, bron en licentie in `commons.json`).

## Bronnen
- [Rijksmonument 9127](https://monumentenregister.cultureelerfgoed.nl/monumenten/9127), [bergenopzoom.nu](https://bergenopzoom.nu/en/the-maid-theatre/)
- [Commons: Theater de Maagd](https://commons.wikimedia.org/wiki/Category:Theater_de_Maagd)
- PDOK: BAG-omtrek, AHN-laserhoogte, luchtfoto; 3DBAG voor de buurpanden (alleen in de renders)

## Gemeten / afgeleid
- Plattegrond uit de BAG, dak- en torenhoogten uit de laser, voorgevelverdeling uit de foto van 2023 (46,8 px/m).

## Aangenomen
- Rechterzijgevel: gelijk aan de linker (geen foto gevonden). Koor: blinde vensters aan beide kanten; aan een kant te zien op de luchtfoto.
- Ramen en deuren van de bijgebouwen, deurtjes en keldervensters in de zijgevels, onderkant van de kerkvensters.
- Treden van de trap (7 x 125 mm): hoogteverschil uit de laser, verdeling geschat.
- Het smeedijzeren hek uit de monumentbeschrijving staat op geen van de foto's en is niet gemodelleerd. Het interieur ook niet.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's PDOK (CC BY 4.0) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

De scripts zijn geschreven voor een map `~/Programming/de-maagd` en een eigen Blender-omgeving in `~/.cache/klussen-render`; pas die paden zo nodig aan.
