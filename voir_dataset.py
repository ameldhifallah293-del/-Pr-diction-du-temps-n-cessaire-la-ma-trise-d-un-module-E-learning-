import sqlite3
import pandas as pd

# Connexion à la base
conn = sqlite3.connect("elearning.db")

# Charger la table dans un DataFrame Pandas
df = pd.read_sql_query("SELECT * FROM dataset", conn)

print(df)

conn.close()
