"""Vlastnosti dílčích povodí (Příloha 4).

Vytvoří řádky sekce [SUBCATCHMENTS] programu SWMM.
Vstup:  parcely_vyber.geojson (atributy id1, rain_gage, outlet, plocha, imprev, Width, slope1)
Výstup: swmm_parcely_properties.txt
"""
import json as js

with open('parcely_vyber.geojson', encoding='utf-8') as f:
    data = js.load(f)

vysledek = []
for feature in data["features"]:
    p = feature["properties"]
    # Name  RainGage  Outlet  Area  %Imperv  Width  %Slope  CurbLen
    vysledek.append(
        f"{p['id1']}    {p['rain_gage']}    {p['outlet']}    {p['plocha']}    "
        f"{p['imprev']}    {p['Width']}    {p['slope1']}    0"
    )

with open("swmm_parcely_properties.txt", 'w') as output:
    for row in vysledek:
        output.write(row + '\n')
