import sqlite3
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Charger dataset
conn = sqlite3.connect("elearning.db")
df = pd.read_sql_query("SELECT * FROM dataset", conn)
conn.close()

# Encodage de id_module (ex: M01 → 0, M12 → 1…)
encoder = LabelEncoder()
df['id_module_encoded'] = encoder.fit_transform(df['id_module'])

# Définition des features
X = df[['id_module_encoded', 'difficulte', 'niveau_initial',
        'heures_total', 'nb_sessions', 'score_final']]

y = df['temps_re_pour_maitriser']

print("\n=== Données prêtes pour le ML ===")
print(X.head())
print("\n=== Variable cible ===")
print(y.head())
