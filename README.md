# Tableau de Bord COVID-19

Projet Python Flask de visualisation interactive des donnees COVID-19 (croissance hebdomadaire des deces).

## Fonctionnalites
- Filtres par region/pays et par date
- Graphiques interactifs avec Plotly
- Stockage des donnees en SQLite (a partir d'un CSV)
- Export CSV des donnees filtrees

## Lancer le projet
1. Installer les dependances :
   pip install -r requirements.txt
2. Placer le fichier `weekly-growth-covid-deaths.csv` dans le dossier `data/`.
3. Creer la base SQLite : python init_db.py
4. Lancer l'application : python app.py
5. Ouvrir http://127.0.0.1:5000

## Technologies
- Flask
- Pandas
- SQLite
- Plotly

## Source des donnees
Our World in Data : https://ourworldindata.org/coronavirus