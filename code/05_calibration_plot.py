"""Measured vs. simulated runoff from a green roof (Section 4.2.4).

Inputs: model_kalibrace.txt (SWMM output), mereni.txt (DERIC measurements),
        both tab-separated with a 'cas' (time) column.
Note: loading of the measured data (df) was not shown in the thesis; the file name is assumed.
"""
import pandas as pd
import plotly.graph_objects as go

# import files
df8 = pd.read_csv('model_kalibrace.txt', sep='\t')
df = pd.read_csv('mereni.txt', sep='\t')

fig = go.Figure()

# Measurement
fig.add_trace(go.Scatter(x=df['cas'], y=df['0.1'], name="Reference", line_shape='spline'))

# LID control, composition 3
fig.add_trace(go.Scatter(x=df8['cas'], y=df8['11'], name="Composition 3", line_shape='spline'))

fig.update_layout(title="Green roof composition 3", autosize=False, width=985, height=454)
fig.update_xaxes(title_text="Time")
fig.update_yaxes(title_text="Flow [l/min]")
fig.show()
