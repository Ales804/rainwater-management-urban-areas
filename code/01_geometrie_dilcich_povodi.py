"""Geometrie dílčích povodí (Příloha 4).

Převede polygony parcel z GeoJSON do textového formátu sekce [POLYGONS] programu SWMM.
Vstup:  parcely_vyber.geojson
Výstup: swmm_parcely.txt
"""
import json as js

# open file
with open('parcely_vyber.geojson', encoding='utf-8') as f:
    data = js.load(f)

# for every subcatchment (FID) write all x, y coordinates
vysledek = []
for feature in data["features"]:
    fid = feature["properties"]["id1"]
    for xy in feature["geometry"]["coordinates"][0][0]:
        x, y = xy[0], xy[1]
        vysledek.append(f"{fid}        {round(x, 3)}        {round(y, 3)}")

# output file in .txt
with open("swmm_parcely.txt", 'w') as output:
    for row in vysledek:
        output.write(row + '\n')
