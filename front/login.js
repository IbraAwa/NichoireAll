// =====================================================
//  Page de connexion
//  Route appelée : POST /auth/login  ->  { token, username, role }
// =====================================================

async function seConnecter(evenement) {
  evenement.preventDefault();   // empêche la page de se recharger
  const erreur = document.getElementById("erreur");
  erreur.textContent = "";

  // a. On prépare les données à envoyer
  const identifiants = {
    username: document.getElementById("username").value,
    password: document.getElementById("password").value,
  };

  // b. On appelle l'API
  let reponse;
  try {
    reponse = await fetch(`${API_URL}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(identifiants),
    });
  } catch (e) {
    erreur.textContent = "API injoignable : as-tu lancé « python run.py » dans le dossier back ?";
    return;
  }

  // c. On regarde la réponse
  const resultat = await reponse.json();
  if (!reponse.ok) {
    erreur.textContent = resultat.error;   // « Nom d'utilisateur ou mot de passe incorrect. »
    return;
  }

  enregistrerSession(resultat);            // on garde le jeton dans le navigateur
  window.location.href = "index.html";     // retour à l'accueil, connecté
}

document.getElementById("form-connexion").addEventListener("submit", seConnecter);
