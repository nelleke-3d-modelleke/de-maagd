# Theater De Maagd, Bergen op Zoom – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/de-maagd/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/de-maagd/)**

![de-maagd](renders/grote_markt.png)


Voormalige H. Maagdkerk (1824-1829, geveltorentje 1846, theater sinds 1990), Grote Markt 32, rijksmonument 9127. Alleen de buitenkant, met de gevel zoals die er sinds de renovatie van 2026 uitziet: letters THEATER DE MAAGD, wit en zandtinten met rode accenten.

![avond](renders/grote_markt_avond.png)

- `model/De_Maagd.FCStd` – model in mm. x = langs de voorgevel, y = naar het koor, z = 0 = bordes voor de deuren (NAP + 10,6 m).
- `scripts/bouw.sh` bouwt het model (FreeCAD moet draaien), `inkleuren.py` in de FreeCAD-console geeft kleuren, `renders.sh` maakt alle beelden, `controle_hoogte.py lokaal` vergelijkt met de laser.
- `GEVEL=oud scripts/bouw.sh` bouwt de gevel van voor de renovatie (DE MAAGD, crème en zand, zonder rood).
- `scripts/buurpanden.py` – de twee huizen aan weerszijden van de steeg. `render.sh --nacht` geeft een avondbeeld met de gevelverlichting.
- `referentie/` – foto's (Wikimedia Commons / RCE, bron en licentie in `commons.json`).

## Bronnen
- [Rijksmonument 9127](https://monumentenregister.cultureelerfgoed.nl/monumenten/9127), [bergenopzoom.nu](https://bergenopzoom.nu/en/the-maid-theatre/)
- [Commons: Theater de Maagd](https://commons.wikimedia.org/wiki/Category:Theater_de_Maagd)
- PDOK: BAG-omtrek, AHN-laserhoogte, luchtfoto; 3DBAG voor de buurpanden (verder weg alleen in de renders)
- Renovatie van 2026: [Internetbode, 1 augustus 2026](https://www.internetbode.nl/bergen-op-zoom/478670/de-maagd-staat-weer-volledig-in-het-zicht-wat-is-er-precies-v) en [ZuidWest Update, 11 september 2026](https://www.zuidwestupdate.nl/nieuws/theater-de-maagd-na-maanden-in-de-steigers-weer-in-volle-glorie/)

## Gemeten / afgeleid
- Plattegrond uit de BAG, dak- en torenhoogten uit de laser, voorgevelverdeling uit de foto van 2023 (46,8 px/m); kleuren, letters en maskers uit persfoto's van 2026.

## Aangenomen
- Gevelverlichting: de armaturen op de attiek en op de zwarte zuilen naast de gevel staan op de foto, maar er is geen avondfoto gevonden. Lichtkleur, bundels en de ledstrips achter de letters zijn aangenomen. De letters zijn nagetekend, het is niet het echte lettertype.
- Buurpanden aan de steeg: omtrek en dak uit 3DBAG, gevelindeling geschat van foto's (ca. 0,15 m), achterkanten niet uitgewerkt.
- Rechterzijgevel: gelijk aan de linker (geen foto gevonden). Koor: blinde vensters aan beide kanten; aan een kant te zien op de luchtfoto.
- Ramen en deuren van de bijgebouwen, deurtjes en keldervensters in de zijgevels, onderkant van de kerkvensters.
- Treden van de trap (7 x 125 mm): hoogteverschil uit de laser, verdeling geschat.
- Het smeedijzeren hek uit de monumentbeschrijving staat op geen van de foto's en is niet gemodelleerd. Het interieur ook niet.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/de-maagd/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
