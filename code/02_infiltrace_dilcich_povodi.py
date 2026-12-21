"""Infiltrace dílčích povodí (Příloha 4).

Vytvoří řádky sekce [INFILTRATION] (Horton) pro budovy.
Vstup:  budovy_vyber01.geojson
Výstup: swmm_budovy_infiltration.txt
"""
import json as js

with open('budovy_vyber01.geojson', encoding='utf-8') as f:
    data = js.load(f)

vysledek = []
for feature in data["features"]:
    fid = feature["properties"]["ID"]
    # MaxRate  MinRate  Decay  DryTime  MaxInfil
    vysledek.append(f"{fid}    76,2     10,92    4   7 0")

with open("swmm_budovy_infiltration.txt", 'w') as output:
    for row in vysledek:
        output.write(row + '\n')
