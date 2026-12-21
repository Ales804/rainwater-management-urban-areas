"""Subcatchment geometry (Appendix 4).

Converts parcel polygons from GeoJSON into the text format of the SWMM [POLYGONS] section.
Input:  parcely_vyber.geojson  (selected parcels)
Output: swmm_parcels.txt
"""
import json

# open file
with open('parcely_vyber.geojson', encoding='utf-8') as f:
    data = json.load(f)

# for every subcatchment (FID) write all x, y coordinates
result = []
for feature in data["features"]:
    fid = feature["properties"]["id1"]
    for xy in feature["geometry"]["coordinates"][0][0]:
        x, y = xy[0], xy[1]
        result.append(f"{fid}        {round(x, 3)}        {round(y, 3)}")

# output file in .txt
with open("swmm_parcels.txt", 'w') as output:
    for row in result:
        output.write(row + '\n')
