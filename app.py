
from flask import Flask, render_template, request, send_file
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.io as pio
import io

app = Flask(__name__,
            template_folder='/content/covid_project/templates',
            static_folder='/content/covid_project/static')
DB_PATH = '/content/covid_project/covid.db'

def get_data(region=None, date_debut=None, date_fin=None):
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT * FROM weekly_death_growth WHERE 1=1"
    params = []
    if region and region != "Toutes":
        query += " AND region = ?"
        params.append(region)
    if date_debut:
        query += " AND date >= ?"
        params.append(date_debut)
    if date_fin:
        query += " AND date <= ?"
        params.append(date_fin)
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

@app.route('/', methods=['GET'])
def index():
    region = request.args.get('region', 'Toutes')
    date_debut = request.args.get('date_debut', '2020-01-01')
    date_fin = request.args.get('date_fin', '2024-12-31')

    df = get_data(region, date_debut, date_fin)

    conn = sqlite3.connect(DB_PATH)
    regions = pd.read_sql_query(
        "SELECT DISTINCT region FROM weekly_death_growth ORDER BY region", conn
    )['region'].tolist()
    conn.close()

    fig = px.line(
        df, x='date', y='weekly_death_growth', color='region',
        title=f"Weekly death growth (%) - {region}",
        labels={'weekly_death_growth': 'Weekly death growth (%)', 'date': 'Date'}
    )
    fig.update_layout(template="plotly_white")
    fig.update_yaxes(range=[-100, 200])  # zoome sur la zone lisible
    graph_html = pio.to_html(fig, full_html=False, include_plotlyjs='cdn')

    return render_template(
        'index.html',
        graph_html=graph_html,
        regions=regions,
        selected_region=region,
        date_debut=date_debut,
        date_fin=date_fin,
        data_count=len(df)
    )

@app.route('/export')
def export_csv():
    region = request.args.get('region', 'Toutes')
    date_debut = request.args.get('date_debut', '2020-01-01')
    date_fin = request.args.get('date_fin', '2024-12-31')

    df = get_data(region, date_debut, date_fin)
    output = io.BytesIO()
    df.to_csv(output, index=False)
    output.seek(0)

    return send_file(output, mimetype='text/csv',
                     as_attachment=True, download_name='export_covid.csv')

if __name__ == '__main__':
    app.run(port=5000)
