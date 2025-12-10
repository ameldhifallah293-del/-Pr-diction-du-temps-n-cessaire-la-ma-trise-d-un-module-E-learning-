import sqlite3
import pandas as pd

# Connexion à la base
conn = sqlite3.connect("elearning.db")

# Charger le dataset
df = pd.read_sql_query("SELECT * FROM dataset", conn)
conn.close()

print("\n=== Aperçu du dataset ===")
print(df.head())

print("\n=== Informations ===")
print(df.info())

print("\n=== Statistiques ===")
print(df.describe())
