"""Porovnání měřeného a simulovaného odtoku z vegetační střechy (kap. 4.2.4).

Vstupy: model_kalibrace.txt (výstup SWMM), mereni.txt (měření EC DERIC),
        oba oddělené tabulátorem se sloupcem 'cas'.
Pozn.: načtení měření (df) v práci nebylo uvedeno, název souboru je doplněn.
"""
import pandas as pd
import plotly.graph_objects as go

# import files
df8 = pd.read_csv('model_kalibrace.txt', sep='\t')
df = pd.read_csv('mereni.txt', sep='\t')

fig = go.Figure()

# Měření
fig.add_trace(go.Scatter(x=df['cas'], y=df['0.1'], name="Reference", line_shape='spline'))

# LID control skladba 3
fig.add_trace(go.Scatter(x=df8['cas'], y=df8['11'], name="Skladba 3", line_shape='spline'))

fig.update_layout(title="Skladba 3 vegetační střechy", autosize=False, width=985, height=454)
fig.update_xaxes(title_text="Čas")
fig.update_yaxes(title_text="Průtok [l/min]")
fig.show()
