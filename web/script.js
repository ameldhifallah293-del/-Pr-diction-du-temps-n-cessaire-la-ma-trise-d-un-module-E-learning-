// script.js
const API_URL = "http://127.0.0.1:5000/predict";

const form = document.getElementById("predict-form");
const resultSection = document.getElementById("result");
const resultValue = document.getElementById("result-value");
const resultInfo = document.getElementById("result-info");
const errorBox = document.getElementById("error");
const submitBtn = document.getElementById("submit-btn");
const resetBtn = document.getElementById("reset-btn");

function showError(msg){
  errorBox.textContent = msg;
  errorBox.classList.remove("hidden");
  resultSection.classList.add("hidden");
}

function showResult(hours){
  errorBox.classList.add("hidden");
  resultSection.classList.remove("hidden");
  resultValue.textContent = `${hours} heures`;
  const minutes = Math.round(hours * 60);
  resultInfo.textContent = `(${minutes} minutes environ)`;
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  submitBtn.disabled = true;
  submitBtn.textContent = "Prédiction en cours...";

  // Build payload
  const payload = {
    id_module: document.getElementById("id_module").value,
    difficulte: Number(document.getElementById("difficulte").value),
    niveau_initial: Number(document.getElementById("niveau_initial").value),
    heures_total: Number(document.getElementById("heures_total").value),
    nb_sessions: Number(document.getElementById("nb_sessions").value),
    score_final: Number(document.getElementById("score_final").value)
  };

  // Basic validation
  if(payload.difficulte < 1 || payload.difficulte > 5){
    showError("La difficulté doit être entre 1 et 5.");
    submitBtn.disabled = false;
    submitBtn.textContent = "Prédire";
    return;
  }

  try {
    const resp = await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });

    if(!resp.ok){
      const txt = await resp.text();
      showError(`Erreur API (${resp.status}) : ${txt}`);
      submitBtn.disabled = false;
      submitBtn.textContent = "Prédire";
      return;
    }

    const data = await resp.json();
    if(data.temps_estime_pour_maitriser !== undefined){
      showResult(data.temps_estime_pour_maitriser);
    } else {
      showError("Réponse inattendue de l'API.");
    }

  } catch (err) {
    showError("Impossible de joindre l'API. Vérifie que Flask est lancé et autorise les requêtes (CORS).");
    console.error(err);
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Prédire";
  }
});

resetBtn.addEventListener("click", () => {
  form.reset();
  resultSection.classList.add("hidden");
  errorBox.classList.add("hidden");
});
