# Rainwater Management in Urban Areas
*Nakládání se srážkovými vodami v urbanizovaném území*

Master's thesis · Bc. Aleš Haška · Brno University of Technology, Faculty of Civil Engineering,
Institute of Municipal Water Management · Supervisor: doc. Ing. Jaroslav Raclavský, Ph.D. · Brno 2023

📄 Full text (in Czech): [BUT theses – detail 143693](https://www.vut.cz/studenti/zav-prace/detail/143693)

🇨🇿 Czech version of this repository: branch [`cesky`](../../tree/cesky)

## Abstract
The thesis focuses on stormwater management in urban areas, with a focus on green (vegetated) roofs.
It presents the testing of green-roof compositions at the DERIC experimental centre, where they are
tested to refine existing knowledge of how green roofs behave in real conditions, and summarises the
current knowledge of green-roof compositions. It explains how to enter these compositions into the
LID (Low Impact Development) module of SWMM (Storm Water Management Model). For each roof composition,
parameters were compiled that gave the best agreement between simulation and measured data. After a
satisfactory match, two compositions were selected and applied to a specific area. A rainfall-runoff
model of that area already existed from a previous research project, but new sub-catchments had to be
generated for it; this was done in Python. Runoff reduction from the area of interest was then analysed.

**Keywords:** green roof, SWMM, blue-green infrastructure, LID, DERIC, Python

## Repository contents
| Path | Description |
|---|---|
| `code/01–04_*.py` | Scripts from Appendix 4 – convert GeoJSON (parcels, buildings) into sections of the SWMM input file (`[POLYGONS]`, `[INFILTRATION]`, `[SUBCATCHMENTS]`, `[SUBAREAS]`) |
| `code/05_calibration_plot.py` | Plot of measured vs. simulated runoff (Plotly), Section 4.2.4 |
| `data/lid_calibrated_parameters.csv` | Calibrated LID parameters for green-roof compositions 1–5 (Appendix 3) |

Input data (GeoJSON, DERIC measurements, SWMM model) are not included. The scripts keep the
original input file names and GeoJSON attribute names used in the thesis (e.g. `parcely_vyber.geojson`,
`plocha` = area).

## Thesis structure
1. Introduction · 2. Objectives
3. Theoretical part – climate change, blue-green infrastructure, overview of stormwater management measures
4. Practical part – green roofs and DERIC measurements, SWMM LID module and calibration, application to the study area
5. Conclusion · 6. Summary

## Running the scripts
```bash
pip install -r code/requirements.txt
python code/01_subcatchment_geometry.py
```

## Citation
HAŠKA, Aleš. *Nakládání se srážkovými vodami v urbanizovaném území* [Rainwater Management in Urban Areas].
Brno, 2023. Master's thesis. Brno University of Technology, Faculty of Civil Engineering,
Institute of Municipal Water Management. Supervisor doc. Ing. Jaroslav Raclavský, Ph.D.
