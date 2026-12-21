"""Doplňující informace dílčích povodí (Příloha 4).

Vytvoří řádky sekce [SUBAREAS] programu SWMM pro budovy.
Vstup:  budovy_vyber01.geojson
Výstup: swmm_budovy_subareas.txt
"""
import json as js

with open('budovy_vyber01.geojson', encoding='utf-8') as f:
    data = js.load(f)

vysledek = []
for feature in data["features"]:
    fid = feature["properties"]["ID"]
    # N-Imperv  N-Perv  S-Imperv  S-Perv  PctZero  RouteTo
    vysledek.append(f"{fid}    0.016667   0.1428571   2   3 25   OUTLET")

with open("swmm_budovy_subareas.txt", 'w') as output:
    for row in vysledek:
        output.write(row + '\n')
