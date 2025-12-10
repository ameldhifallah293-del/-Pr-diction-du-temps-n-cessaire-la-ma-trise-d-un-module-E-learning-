import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor
import numpy as np

# Charger base
conn = sqlite3.connect("elearning.db")
df = pd.read_sql_query("SELECT * FROM dataset", conn)
conn.close()

# Encodage des modules
encoder = LabelEncoder()
df['id_module_encoded'] = encoder.fit_transform(df['id_module'])

# Features et cible
X = df[['id_module_encoded', 'difficulte', 'niveau_initial',
        'heures_total', 'nb_sessions', 'score_final']]
y = df['temps_re_pour_maitriser']

# Split train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------------
# MODELE 1 : Regression Linéaire
# ---------------------
model_lr = LinearRegression()
model_lr.fit(X_train, y_train)
pred_lr = model_lr.predict(X_test)

# ---------------------
# MODELE 2 : Random Forest
# ---------------------
model_rf = RandomForestRegressor(n_estimators=200, random_state=42)
model_rf.fit(X_train, y_train)
pred_rf = model_rf.predict(X_test)

# ---------------------
# ÉVALUATION
