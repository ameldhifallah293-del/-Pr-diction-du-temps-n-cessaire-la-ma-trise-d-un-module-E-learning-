import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
import joblib

# Chargement du dataset
conn = sqlite3.connect("elearning.db")
df = pd.read_sql_query("SELECT * FROM dataset", conn)
conn.close()

# Encodage de id_module
encoder = LabelEncoder()
df['id_module_encoded'] = encoder.fit_transform(df['id_module'])

# Features & cible
X = df[['id_module_encoded', 'difficulte', 'niveau_initial',
        'heures_total', 'nb_sessions', 'score_final']]
y = df['temps_re_pour_maitriser']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Modèle Random Forest (plus performant)
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Sauvegarde du modèle
joblib.dump(model, 'model.pkl')

# Sauvegarde de l’encoder
joblib.dump(encoder, 'encoder.pkl')

print("Modèle et encoder sauvegardés avec succès !")
