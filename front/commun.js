// =====================================================
//  Ce qui sert aux deux pages
// =====================================================

// L'adresse de notre API Flask
const API_URL = "http://localhost:8000";

// BONUS · LE DIRECT VIDÉO
// Pour chaque nichoir qui a une caméra en direct : son numéro -> l'adresse de son flux.
// L'adresse est affichée par « python3 5_flux_video.py » sur le Raspberry.
// Exemple : const FLUX_VIDEO = { 1: "http://192.168.1.42:8080/stream.mjpg" };
const FLUX_VIDEO = {
  // 1: "http://IP-DU-RASPBERRY:8080/stream.mjpg",
};


// "2026-12-03 07:08:14" (heure UTC envoyée par l'API) -> "3 décembre · 8 h 08"
function formaterDate(texte) {
  const date = new Date(texte.replace(" ", "T") + "Z");
  const jour = date.toLocaleDateString("fr-BE", { day: "numeric", month: "long" });
  const minutes = String(date.getMinutes()).padStart(2, "0");
  return `${jour} · ${date.getHours()} h ${minutes}`;
}


// "2026-12-03 07:08:14" -> "il y a 4 min"
function ilYa(texte) {
  const date = new Date(texte.replace(" ", "T") + "Z");
  const minutes = Math.floor((Date.now() - date.getTime()) / 60000);

  if (minutes < 1) {
    return "à l'instant";
  }
  if (minutes < 60) {
    return `il y a ${minutes} min`;
  }
  const heures = Math.floor(minutes / 60);
  if (heures < 24) {
    return `il y a ${heures} h`;
  }
  const jours = Math.floor(heures / 24);
  return `il y a ${jours} jour${jours > 1 ? "s" : ""}`;
}


// Le HTML d'une photo dans son cadre.
// Si l'image ne charge pas, onerror la retire : on voit alors l'oiseau dessiné.
function htmlPhoto(photo) {
  return `
    <div class="photo">
      <img src="${photo.image_url}" alt="${photo.species ?? "Oiseau"}" onerror="this.remove()">
    </div>
  `;
}


// =====================================================
//  LA CONNEXION
//  - visiteur (pas connecté) : il peut seulement regarder
//  - professeur ou élève     : il peut créer, modifier, supprimer
//  Le jeton reçu à la connexion est gardé dans le navigateur (localStorage).
// =====================================================

const CLE_SESSION = "nichoir-session";

// La session : { token, username, role }, ou null pour un visiteur
function lireSession() {
  const texte = localStorage.getItem(CLE_SESSION);
  return texte ? JSON.parse(texte) : null;
}

function enregistrerSession(session) {
  localStorage.setItem(CLE_SESSION, JSON.stringify(session));
}

function seDeconnecter() {
  localStorage.removeItem(CLE_SESSION);
  window.location.reload();
}

// Les rôles qui ont le droit de modifier (comme ROLES_ECRITURE dans back/app/securite.py)
function peutModifier() {
  const session = lireSession();
  return session !== null && ["professeur", "eleve"].includes(session.role);
}

// L'en-tête à ajouter aux demandes qui créent, modifient ou suppriment
function enTeteConnexion() {
  const session = lireSession();
  return session ? { Authorization: `Bearer ${session.token}` } : {};
}

// À appeler après une demande protégée : 401 = jeton absent ou expiré -> on se reconnecte
function verifierConnexion(reponse) {
  if (reponse.status === 401) {
    localStorage.removeItem(CLE_SESSION);
    alert("Ta connexion a expiré : reconnecte-toi.");
    window.location.href = "login.html";
    return false;
  }
  return true;
}

// Le petit bloc en haut à droite : « Se connecter » ou « eleve (élève) · Se déconnecter »
// + cache tout ce qui a la classe "reserve-connecte" quand on est visiteur
function afficherSession() {
  const session = lireSession();
  const zone = document.getElementById("session");
  const noms = { professeur: "professeur", eleve: "élève" };

  if (session) {
    zone.innerHTML = `
      <span class="badge-role">${session.username} · ${noms[session.role] ?? session.role}</span>
      <button class="lien-bouton" onclick="seDeconnecter()">Se déconnecter</button>`;
  } else {
    zone.innerHTML = `<span class="badge-role visiteur">Visiteur</span> <a href="login.html">Se connecter</a>`;
  }

  document.body.classList.toggle("visiteur", !peutModifier());
}
