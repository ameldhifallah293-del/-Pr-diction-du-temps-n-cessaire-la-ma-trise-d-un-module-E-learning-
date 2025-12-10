import sqlite3
import random

# -----------------------------
# 1. Connexion à la base
# -----------------------------
conn = sqlite3.connect("elearning.db")
cursor = conn.cursor()

# -----------------------------
# 2. Création de la table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS dataset (
    id_etudiant INTEGER,
    id_module TEXT,
    difficulte INTEGER,
    niveau_initial INTEGER,
    heures_total REAL,
    nb_sessions INTEGER,
    score_final REAL,
    temps_re_pour_maitriser REAL
)
""")

# -----------------------------
# 3. Génération données cohérentes
# -----------------------------

modules = ["M01", "M02", "M03", "M04", "M12", "M15", "M20"]

for i in range(100):
    id_etudiant = 100 + i
    id_module = random.choice(modules)
    difficulte = random.randint(1, 5)
    niveau_initial = random.randint(1, 5)

    # Heures déjà étudiées (ne dépend pas du niveau)
    heures_total = round(random.uniform(2, 12), 1)

    nb_sessions = random.randint(1, 10)

    # ✔ Score sur 20 (CORRECT)
    score_final = round(random.uniform(0, 20), 1)

    # -------------------------------------------------
    # FORMULE COHÉRENTE avec score sur 20
    # -------------------------------------------------
    temps_re_pour_maitriser = (
        (difficulte * 3) +                        # difficulté ↑ => temps ↑
        (6 - niveau_initial) * 2 +                # niveau ↑ => temps ↓
        (20 - score_final) * 0.3 +                # score ↑ => temps ↓
        (12 - heures_total) * 0.3 +               # heures ↑ => temps ↓
        (5 - nb_sessions) * 0.4                   # sessions ↑ => temps ↓
    )

    # On impose un minimum réaliste
    temps_re_pour_maitriser = max(temps_re_pour_maitriser, 3)
    temps_re_pour_maitriser = round(float(temps_re_pour_maitriser), 2)

    cursor.execute("""
        INSERT INTO dataset (
            id_etudiant, id_module, difficulte, niveau_initial,
            heures_total, nb_sessions, score_final, temps_re_pour_maitriser
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        id_etudiant, id_module, difficulte, niveau_initial,
        heures_total, nb_sessions, score_final, temps_re_pour_maitriser
    ))

# -----------------------------
# 4. Sauvegarde
# -----------------------------
conn.commit()
conn.close()

print("Base de données 'elearning.db' créée avec SUCCESS (score sur 20) !")
