# Nakládání se srážkovými vodami v urbanizovaném území
**Rainwater Management in Urban Areas**

Diplomová práce · Bc. Aleš Haška · Vysoké učení technické v Brně, Fakulta stavební,
Ústav vodního hospodářství obcí · vedoucí práce doc. Ing. Jaroslav Raclavský, Ph.D. · Brno 2023

📄 Plný text práce: [Závěrečné práce VUT – detail 143693](https://www.vut.cz/studenti/zav-prace/detail/143693)

## Abstrakt
Diplomová práce se zaměřuje na problematiku nakládání s dešťovými vodami v urbanizovaném území
se zaměřením na vegetační střechy. Je zde publikováno testování skladeb vegetačních střech
v experimentálním centru DERIC. Práce vysvětluje, jak konkrétní skladby vegetačních střech zadávat
do LID (Low Impact Development) modulu programu SWMM (Storm Water Management Model). Pro každou
skladbu byly sestaveny parametry s největší shodou s naměřenými daty; dvě vybrané skladby byly
implementovány do srážko-odtokového modelu konkrétního území. Pro tento model byla pomocí jazyka
Python vygenerována nová dílčí povodí a následně byla analyzována redukce odtoku ze zájmového území.

## Abstract
The thesis focuses on stormwater management in urban areas with a focus on vegetated (green) roofs.
It presents testing of green-roof compositions at the DERIC experimental centre, explains how to
enter them into the LID module of SWMM, calibrates LID parameters against measured runoff, and
applies two compositions to an existing rainfall-runoff model whose sub-catchments were regenerated
with Python. Runoff reduction from the area of interest is then analysed.

**Klíčová slova / Keywords:** vegetační střechy, SWMM, modrozelená infrastruktura, LID, DERIC, Python

## Obsah repozitáře
| Cesta | Popis |
|---|---|
| `code/01–04_*.py` | Skripty z Přílohy 4 – převod GeoJSON (parcely, budovy) do sekcí vstupního souboru SWMM (`[POLYGONS]`, `[INFILTRATION]`, `[SUBCATCHMENTS]`, `[SUBAREAS]`) |
| `code/05_graf_kalibrace.py` | Vykreslení měřeného vs. simulovaného odtoku (Plotly), kap. 4.2.4 |
| `data/lid_kalibrovane_hodnoty.csv` | Kalibrované parametry LID pro skladby 1–5 (Příloha 3) |

Vstupní data (GeoJSON, měření DERIC, model SWMM) nejsou součástí repozitáře.

## Struktura práce
1. Úvod · 2. Cíl práce
3. Teoretická část – klimatická změna, modrozelená infrastruktura, přehled opatření HDV
4. Praktická část – vegetační střechy a měření DERIC, LID modul SWMM a kalibrace, aplikace na zájmovém území
5. Závěr · 6. Summary

## Spuštění skriptů
```bash
pip install -r code/requirements.txt
python code/01_geometrie_dilcich_povodi.py
```

## Citace
HAŠKA, Aleš. *Nakládání se srážkovými vodami v urbanizovaném území*. Brno, 2023. Diplomová práce.
Vysoké učení technické v Brně, Fakulta stavební, Ústav vodního hospodářství obcí.
Vedoucí doc. Ing. Jaroslav Raclavský, Ph.D.
