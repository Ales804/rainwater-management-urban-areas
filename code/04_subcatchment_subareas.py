"""Additional subcatchment information (Appendix 4).

Creates rows of the SWMM [SUBAREAS] section for buildings.
Input:  budovy_vyber01.geojson  (selected buildings)
Output: swmm_buildings_subareas.txt
"""
import json

with open('budovy_vyber01.geojson', encoding='utf-8') as f:
    data = json.load(f)

result = []
for feature in data["features"]:
    fid = feature["properties"]["ID"]
    # N-Imperv  N-Perv  S-Imperv  S-Perv  PctZero  RouteTo
    result.append(f"{fid}    0.016667   0.1428571   2   3 25   OUTLET")

with open("swmm_buildings_subareas.txt", 'w') as output:
    for row in result:
        output.write(row + '\n')
