from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output

DATA = Path(__file__).parent / "data"
genre = pd.read_csv(DATA / "genre_summary.csv")
thresholds = pd.read_csv(DATA / "afrobeat_popularity_thresholds.csv")
corr = pd.read_csv(DATA / "afrobeat_correlations.csv")
artists = pd.read_csv(DATA / "afrobeat_artist_credits_top10.csv")

app = Dash(__name__)
server = app.server

BG = "#101827"
PANEL = "#182438"
TEXT = "#F4F7FB"
MUTED = "#AAB7C8"
ACCENT = "#2DD4BF"

def card(label, value, note=""):
    return html.Div([
        html.Div(label, style={"color": MUTED, "fontSize": "13px"}),
        html.Div(value, style={"color": TEXT, "fontSize": "27px", "fontWeight": "700", "marginTop": "6px"}),
        html.Div(note, style={"color": MUTED, "fontSize": "11px", "marginTop": "4px"})
    ], style={"background": PANEL, "padding": "18px", "borderRadius": "12px", "minWidth": "150px", "flex": "1"})

def graph_style(fig):
    fig.update_layout(
        paper_bgcolor=PANEL, plot_bgcolor=PANEL, font_color=TEXT,
        margin=dict(l=35,r=20,t=45,b=35),
        legend=dict(font=dict(color=TEXT)),
        title_font_size=16
    )
    fig.update_xaxes(gridcolor="#34445C")
    fig.update_yaxes(gridcolor="#34445C")
    return fig

app.layout = html.Div([
    html.Div([
        html.Div("GROUP 28  /  DATA STORY", style={"color": ACCENT, "fontSize": "12px", "letterSpacing": "2px", "fontWeight": "700"}),
        html.H1("What Makes an Afrobeats Hit?", style={"color": TEXT, "marginBottom": "4px"}),
        html.P("Spotify track characteristics across tracks labelled afrobeat, blues, hip-hop and R&B.",
               style={"color": MUTED, "marginTop": "0"})
    ], style={"padding": "26px 30px", "background": PANEL, "borderRadius": "16px", "marginBottom": "18px"}),
    html.Div([
        card("Tracks analysed", "3,864", "After duplicate removal"),
        card("Afrobeat-labelled tracks", "998", "Unique track IDs"),
        card("Afrobeat mean popularity", "24.4", "Spotify popularity score"),
        card("Afrobeat median energy", "0.727", "Highest among four genres"),
        card("Afrobeat tracks scoring 50+", "28", "2.8% of the 998 tracks")
    ], style={"display":"flex","gap":"12px","flexWrap":"wrap","marginBottom":"18px"}),
    html.Div([
        html.Div([
            html.Label("Choose genre", style={"color":MUTED}),
            dcc.Dropdown(id="genre-choice", options=[{"label":x,"value":x} for x in genre.genre],
                         value="Afrobeat", clearable=False, style={"color":"#111827"}),
        ], style={"flex":"1","minWidth":"190px"}),
        html.Div([
            html.Label("Compare metric", style={"color":MUTED}),
            dcc.Dropdown(id="metric-choice",
                         options=[{"label":"Mean popularity","value":"mean_popularity"},
                                  {"label":"Mean danceability","value":"mean_danceability"},
                                  {"label":"Mean energy","value":"mean_energy"},
                                  {"label":"Mean tempo (BPM)","value":"mean_tempo"}],
                         value="mean_popularity", clearable=False, style={"color":"#111827"}),
        ], style={"flex":"1","minWidth":"190px"}),
    ], style={"display":"flex","gap":"16px","flexWrap":"wrap","background":PANEL,"padding":"18px","borderRadius":"12px","marginBottom":"18px"}),
    html.Div([
        html.Div([
            html.H3("Genre comparison", style={"color":TEXT}),
            dcc.Graph(id="genre-chart", config={"displayModeBar":False})
        ], style={"background":PANEL,"padding":"14px","borderRadius":"12px","flex":"1","minWidth":"320px"}),
        html.Div([
            html.H3("Selected genre snapshot", style={"color":TEXT}),
            html.Div(id="genre-snapshot", style={"color":TEXT,"lineHeight":"1.9"})
        ], style={"background":PANEL,"padding":"18px","borderRadius":"12px","flex":"1","minWidth":"260px"})
    ], style={"display":"flex","gap":"16px","flexWrap":"wrap","marginBottom":"18px"}),
    html.Div([
        html.Div([
            html.H3("Afrobeat popularity thresholds", style={"color":TEXT}),
            dcc.Graph(figure=graph_style(px.bar(thresholds, x="minimum_popularity", y="track_count",
                         text="track_count", labels={"minimum_popularity":"Popularity score at least","track_count":"Tracks"},
                         title="Number of tracks at or above each threshold")), config={"displayModeBar":False})
        ], style={"background":PANEL,"padding":"14px","borderRadius":"12px","flex":"1","minWidth":"320px"}),
        html.Div([
            html.H3("Afrobeat feature correlations", style={"color":TEXT}),
            dcc.Graph(figure=graph_style(px.imshow(corr.set_index("feature"), text_auto=True, zmin=-1, zmax=1,
                         color_continuous_scale="RdBu", origin="lower", title="Pearson correlation matrix")),
                      config={"displayModeBar":False})
        ], style={"background":PANEL,"padding":"14px","borderRadius":"12px","flex":"1","minWidth":"320px"})
    ], style={"display":"flex","gap":"16px","flexWrap":"wrap","marginBottom":"18px"}),
    html.Div([
        html.H3("Top artist credits in the afrobeat-labelled subset", style={"color":TEXT}),
        html.P("Ranked by average popularity; only credits with at least two tracks are included. Collaborations remain grouped as recorded in the artists field.",
               style={"color":MUTED}),
        dcc.Graph(figure=graph_style(px.bar(artists.sort_values("average_popularity"),
                    x="average_popularity", y="artist_credit", orientation="h",
                    hover_data=["number_of_tracks","average_energy","average_danceability","average_tempo"],
                    labels={"average_popularity":"Average popularity","artist_credit":"Artist credit"},
                    title="Average popularity by artist credit")), config={"displayModeBar":False})
    ], style={"background":PANEL,"padding":"14px","borderRadius":"12px","marginBottom":"18px"}),
    html.Div([
        html.H3("How to read these results", style={"color":TEXT}),
        html.P("The correlations are small in magnitude: popularity has near-zero linear correlation with danceability (-0.026), energy (-0.051) and tempo (0.005) in this subset. Correlation does not establish causation, and weak Pearson correlations do not rule out nonlinear patterns.",
               style={"color":MUTED}),
        html.P("Dataset limitation: the category is the dataset label 'afrobeat'. Some listed tracks and artist credits may not represent the contemporary Afrobeats market. Interpret results as findings about tracks carrying this dataset label, not all Afrobeats music.",
               style={"color":MUTED}),
        html.P("Source: Group 28 analysis of the Spotify Tracks Dataset. Summary-level dashboard built from the group's reported analysis outputs.",
               style={"color":MUTED,"fontSize":"12px"})
    ], style={"background":PANEL,"padding":"18px","borderRadius":"12px"})
], style={"background":BG,"minHeight":"100vh","padding":"24px","fontFamily":"Arial, sans-serif","maxWidth":"1400px","margin":"auto"})

@app.callback(
    Output("genre-chart","figure"),
    Output("genre-snapshot","children"),
    Input("genre-choice","value"),
    Input("metric-choice","value")
)
def update_genre(genre_name, metric):
    labels = {
        "mean_popularity":"Mean popularity score",
        "mean_danceability":"Mean danceability",
        "mean_energy":"Mean energy",
        "mean_tempo":"Mean tempo (BPM)"
    }
    fig = px.bar(genre, x="genre", y=metric, text=metric,
                 labels={"genre":"Genre",metric:labels[metric]},
                 title=labels[metric] + " by genre")
    fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    fig = graph_style(fig)
    row = genre.loc[genre.genre == genre_name].iloc[0]
    snapshot = [
        html.Div([html.Strong("Tracks: "), f"{int(row.track_count):,}"]),
        html.Div([html.Strong("Mean popularity: "), f"{row.mean_popularity:.2f}"]),
        html.Div([html.Strong("Median popularity: "), f"{row.median_popularity:.2f}"]),
        html.Div([html.Strong("Mean danceability: "), f"{row.mean_danceability:.3f}"]),
        html.Div([html.Strong("Mean energy: "), f"{row.mean_energy:.3f}"]),
        html.Div([html.Strong("Mean tempo: "), f"{row.mean_tempo:.2f} BPM"]),
    ]
    return fig, snapshot

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8050)
