"""Subcatchment infiltration (Appendix 4).

Creates rows of the SWMM [INFILTRATION] section (Horton method) for buildings.
Input:  budovy_vyber01.geojson  (selected buildings)
Output: swmm_buildings_infiltration.txt
"""
import json

with open('budovy_vyber01.geojson', encoding='utf-8') as f:
    data = json.load(f)

result = []
for feature in data["features"]:
    fid = feature["properties"]["ID"]
    # MaxRate  MinRate  Decay  DryTime  MaxInfil
    result.append(f"{fid}    76,2     10,92    4   7 0")

with open("swmm_buildings_infiltration.txt", 'w') as output:
    for row in result:
        output.write(row + '\n')
