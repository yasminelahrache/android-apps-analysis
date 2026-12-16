import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# 1. Données (fichier sauvegardé depuis le notebook)
df_all = pd.read_csv("C:/Users/Ce_Pc/Desktop/android-apps-analysis/dashboard/apps_clean.csv")

# Une seule ligne par application (pour le menu déroulant)
df = df_all.drop_duplicates(subset="App")
liste_apps = sorted(df["App"].dropna().astype(str).unique())

# 2. Graphiques du TP (fixes : ne changent pas avec la sélection)
content = df_all["Content_Rating"].value_counts().reset_index()
content.columns = ["Content_Rating", "Nombre"]

installs_cat = (df_all.groupby("Category")["Installs"].sum()
                .sort_values(ascending=True).reset_index())

# Pie chart
fig_pie = px.pie(content, names="Content_Rating", values="Nombre",
                 title="Répartition des Content Ratings")
fig_pie.update_traces(textposition="outside", textinfo="percent+label")

# Donut chart
fig_donut = px.pie(content, names="Content_Rating", values="Nombre",
                   title="Content Ratings (donut)", hole=0.6)
fig_donut.update_traces(textposition="inside", textinfo="percent+label")

# Histogramme : nombre d'applications par catégorie
fig_hist = px.histogram(df_all, x="Category",
                        title="Nombre d'applications par catégorie")
fig_hist.update_xaxes(categoryorder="total descending")
fig_hist.update_layout(yaxis_title="Nombre d'applications")

# Barres horizontales : téléchargements par catégorie
fig_bar = px.bar(installs_cat, x="Installs", y="Category", orientation="h",
                 title="Téléchargements par catégorie")
fig_bar.update_layout(height=800)

# Scatter : installations en fonction du nombre d'applications par catégorie
df_cat = df_all.groupby("Category").agg(
    Nombre_Apps=("App", "count"),
    Installs=("Installs", "sum")
).reset_index()

fig_scatter = px.scatter(df_cat, x="Nombre_Apps", y="Installs",
                         text="Category", hover_name="Category", log_y=True,
                         title="Installations vs nombre d'applications par catégorie")
fig_scatter.update_traces(textposition="top center", textfont_size=9,
                          marker=dict(size=12))
fig_scatter.update_layout(xaxis_title="Nombre d'applications (concurrence)",
                          yaxis_title="Nombre d'installations (échelle log)",
                          height=600)

# 3. Initialisation de Dash
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1(
        "Tableau de bord - Applications Android (Google Play Store)",
        style={"textAlign": "center"}
    ),

    html.Hr(),

    # Menu déroulant : liste des applications (on peut taper pour chercher)
    html.Label("Sélectionner une application :"),

    dcc.Dropdown(
        id="select-app",
        options=[{"label": a, "value": a} for a in liste_apps],
        value=liste_apps[0],
        clearable=False,
        searchable=True
    ),

    html.Br(),

    # Indicateurs
    html.Div(id="indicateurs"),

    html.Br(),

    # Graphiques (4 graphiques fixes en grille 2x2 + scatter sur toute la largeur)
    html.H3("Analyse globale du marché"),

    html.Div([
        dcc.Graph(figure=fig_pie),
        dcc.Graph(figure=fig_donut),
        dcc.Graph(figure=fig_hist),
        dcc.Graph(figure=fig_bar),
        dcc.Graph(figure=fig_scatter, style={"gridColumn": "span 2"})
    ], style={
        "display": "grid",
        "gridTemplateColumns": "1fr 1fr",
        "gap": "20px",
        "alignItems": "start"
    })

], style={
    "width": "80%",
    "margin": "auto",
    "fontFamily": "Arial"
})


# 4. Callback : mise à jour des indicateurs
@app.callback(
    Output("indicateurs", "children"),
    Input("select-app", "value")
)
def actualiser(value):

    # Récupérer la ligne de l'application sélectionnée
    ligne = df[df["App"] == value].iloc[0]

    rating = ligne["Ratings"]
    installs = ligne["Installs"]
    taille = ligne["Size_MB"]

    # Affichage des indicateurs
    return html.Div([
        html.Div([
            html.H4("Rating"),
            html.H2(f"{rating:.1f}")
        ]),
        html.Div([
            html.H4("Installs"),
            html.H2(installs)
        ]),
        html.Div([
            html.H4("Size"),
            html.H2(f"{taille}MBs")
        ]),
    ], style={"display": "flex", "justifyContent": "space-around", "textAlign": "center",
        "backgroundColor": "#f0f0f0", "padding": "20px", "borderRadius": "10px"
    })


# 5. Lancement de l'application
if __name__ == "__main__":
    app.run(debug=True)
