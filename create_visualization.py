import pandas as pd
import plotly.express as px

df = pd.read_csv("data/processed_data.csv")

# Traduïm els noms dels països al català per poder tenir tota la visualització en català

df["country"] = df["country"].replace({
    "Albania": "Albània",
    "Austria": "Àustria",
    "Belgium": "Bèlgica",
    "Czechia": "Txèquia",
    "Denmark": "Dinamarca",
    "Finland": "Finlàndia",
    "France": "França",
    "Germany": "Alemanya",
    "Ireland": "Irlanda",
    "Italy": "Itàlia",
    "Luxembourg": "Luxemburg",
    "Netherlands": "Països Baixos",
    "Norway": "Noruega",
    "Poland": "Polònia",
    "Portugal": "Portugal",
    "Spain": "Espanya",
    "Sweden": "Suècia",
    "Switzerland": "Suïssa",
    "Ukraine": "Ucraïna",
    "United Kingdom": "Regne Unit"
})

# Ordenem les dades per país i any

df = df.sort_values(["country", "year"])

# Mostrem els 5 primers països per no saturar la visualització, després l'usuari pot triar els països que vulgui

countries = df["country"].unique()[:5]
years = sorted(df["year"].unique())

# Afegim el nom de cada país a l'últim punt de la línia

df["label"] = df["country"].where(df["year"] == years[-1], "")

# Creem el gràfic Connected Scatter Plot

fig = px.line(
    df,
    x="pib",
    y="electric_percentage",
    color="country",
    text="label",
    markers=True,
    template="plotly_white",
    color_discrete_sequence=px.colors.qualitative.Alphabet,
    labels={
        "country": "<b>Països</b>",
        "pib": "<b>PIB per càpita, PPA ($ a preus internacionals actuals)</b>",
        "electric_percentage": "<b>Percentatge de matriculacions de vehicles 100 % elèctrics</b>"
    },
    custom_data=["country", "year", "electric_registrations", "total_registrations"]
)

# Amaguem els altres països

for trace in fig.data:
    if trace.name not in countries:
        trace.visible = "legendonly"

# Personalitzem els punts i les dades que es mostren en passar el ratolí per sobre

fig.update_traces(
    textposition="top center",
    marker_opacity=1,
    marker_size=[8] * (len(years) - 1) + [15],
    hovertemplate=(
        "<b>%{customdata[0]} · %{customdata[1]}</b><br>"
        "Quota de matriculacions elèctriques: %{y:.2f} %<br>"
        "PIB per càpita (PPA): %{x:,.0f} $<br>"
        "Matriculacions elèctriques: %{customdata[2]:,.0f}<br>"
        "Matriculacions totals: %{customdata[3]:,.0f}<extra></extra>"
    )
)

# Definim la mida dels punts segons l'any seleccionat

steps = []

for i, year in enumerate(years):
    sizes = [8] * len(years)
    sizes[i] = 15

    steps.append(dict(
        label=str(year),
        method="restyle",
        args=[{"marker.size": [sizes]}]
    ))

# Afegim el títol, el subtítol, les unitats i el slider

fig.update_layout(
    title="<b>Els països amb un PIB per càpita semblant tenen quotes de matriculació elèctrica diferents?</b>",
    title_font_size=25,
    title_x=0.5,
    title_subtitle_text="Evolució del percentatge de matriculacions de vehicles elèctrics en relació amb el PIB per càpita de 20 països europeus entre el 2020 i el 2025.",
    title_subtitle_font_size=16,
    xaxis_tickformat=",.0f",
    yaxis_ticksuffix=" %",
    yaxis_rangemode="tozero",
    separators=",.",
    margin=dict(t=100, b=180),
    sliders=[dict(
        steps=steps,
        active=len(years) - 1,
        pad=dict(t=70),
        currentvalue_visible=False
    )]
)

# Afegim les fonts i la llicència de les dades

fig.add_annotation(
    text=(
        'Fonts: <a href="https://ember-energy.org/data/monthly-ev-sales-data/">Ember</a>'
        ' i <a href="https://datos.bancomundial.org/indicador/NY.GDP.PCAP.PP.CD">Banco Mundial</a>'
        '  ·  Llicència: CC BY 4.0'
    ),
    xref="paper",
    yref="paper",
    x=1,
    y=0,
    xshift=130,
    yshift=-165,
    xanchor="right",
    showarrow=False
)

# Generem el fitxer HTML

fig.write_html("index.html")
fig.show()