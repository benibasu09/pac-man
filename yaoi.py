import numpy as np
import altair as alt

chart = alt.Chart().mark_arc(color="gold").encode(
    theta=alt.ThetaDatum((5 / 8) * np.pi).scale(None),
    theta2=alt.Theta2Datum((19 / 8) * np.pi),
    radius=alt.RadiusDatum(100).scale(None),
)

chart.save('grafico.html')
