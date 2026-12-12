# Group 28 — What Makes an Afrobeats Hit?

A Dash + Plotly dashboard built from the summary outputs reported by Group 28's exploratory analysis of the Spotify Tracks Dataset.

## Important data scope
This version uses aggregated outputs supplied in the project conversation, not the original track-level CSV. The charts and filters therefore operate on summary statistics. It does not offer track-level search, track-level scatterplots, or arbitrary date/artist filtering.

The genre label in the source data is `afrobeat`. Some artist/track examples suggest the label may include music outside the contemporary Afrobeats market. Interpret the findings as applying to tracks carrying that dataset label.

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Run `pip install -r requirements.txt`.
4. Run `python app.py`.
5. Open `http://127.0.0.1:8050`.

## Deploy to Render
1. Create a GitHub repository and upload the contents of this folder (keep the `data/` folder).
2. In Render, choose **New +** → **Web Service**, connect the repository.
3. Render should detect `render.yaml`; if not, set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:server`
4. Deploy. Render will provide the public URL after a successful build.

## Data files
- `data/genre_summary.csv`
- `data/afrobeat_popularity_thresholds.csv`
- `data/afrobeat_correlations.csv`
- `data/afrobeat_artist_credits_top10.csv`

## Method notes
- Final cleaned dataset: 3,864 rows × 20 columns, 3,864 unique track IDs, no missing values.
- Genre counts: afrobeat 998, blues 937, hip-hop 991, r-n-b 938.
- IQR-flagged observations were retained; they were not automatically removed.
- Correlation is association, not causation.
- Artist-credit rankings preserve semicolon-separated collaborations as grouped credits and require at least two tracks.
