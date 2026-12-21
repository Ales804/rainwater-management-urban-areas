"""Subcatchment properties (Appendix 4).

Creates rows of the SWMM [SUBCATCHMENTS] section.
Input:  parcely_vyber.geojson (attributes id1, rain_gage, outlet,
        plocha = area, imprev = % impervious, Width, slope1)
Output: swmm_parcels_properties.txt
"""
import json

with open('parcely_vyber.geojson', encoding='utf-8') as f:
    data = json.load(f)

result = []
for feature in data["features"]:
    p = feature["properties"]
    # Name  RainGage  Outlet  Area  %Imperv  Width  %Slope  CurbLen
    result.append(
        f"{p['id1']}    {p['rain_gage']}    {p['outlet']}    {p['plocha']}    "
        f"{p['imprev']}    {p['Width']}    {p['slope1']}    0"
    )

with open("swmm_parcels_properties.txt", 'w') as output:
    for row in result:
        output.write(row + '\n')
