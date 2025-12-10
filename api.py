from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app) # On active CORS pour accepter les requêtes provenant du frontend)

 # Charger le modèle & l'encoder
model = joblib.load('model.pkl')
encoder = joblib.load('encoder.pkl')

@app.route('/predict', methods=['POST'])
def predict():

    data = request.json

    # Récupération des données du JSON
    id_module = data['id_module']
    difficulte = data['difficulte']
    niveau_initial = data['niveau_initial']
    heures_total = data['heures_total']
    nb_sessions = data['nb_sessions']
    score_final = data['score_final']

    # Encodage du module
    id_module_encoded = encoder.transform([id_module])[0]

    features = np.array([
        id_module_encoded,
        difficulte,
        niveau_initial,
        heures_total,
        nb_sessions,
        score_final
    ]).reshape(1, -1)

    # Prédiction
    prediction = model.predict(features)[0]

    return jsonify({
        "temps_estime_pour_maitriser": round(prediction, 2)
    })


@app.route('/', methods=['GET'])
def home():
    return "API Machine Learning : Prédiction du temps nécessaire (E-learning)"

if __name__ == '__main__':
    app.run(debug=True)