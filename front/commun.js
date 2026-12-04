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
  5: "http://10.10.23.83:8080/stream.mjpg",   // nichoir 5 (Raspberry nichoire-5)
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


// =====================================================
//  SÉCURITÉ : ne JAMAIS mettre un texte venu de l'API tel quel dans innerHTML.
//  Un nom de nichoir comme  <img src=x onerror="…">  serait exécuté par le navigateur
//  (faille XSS). echapper() transforme < > & " ' en texte inoffensif.
// =====================================================
function echapper(valeur) {
  return String(valeur ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

// Une adresse d'image n'est acceptée que si elle commence par http:// ou https://
function adresseSure(adresse) {
  try {
    const url = new URL(adresse);
    return url.protocol === "http:" || url.protocol === "https:" ? url.href : "";
  } catch {
    return "";
  }
}


// Le HTML d'une photo dans son cadre.
// Si l'image ne charge pas, onerror la retire : on voit alors l'oiseau dessiné.
function htmlPhoto(photo) {
  return `
    <div class="photo">
      <img src="${echapper(adresseSure(photo.image_url))}" alt="${echapper(photo.species ?? "Oiseau")}" onerror="this.remove()">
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

// La session : { token, username, role, expires_at }, ou null pour un visiteur.
// Une session expirée est effacée tout de suite.
function lireSession() {
  try {
    const session = JSON.parse(localStorage.getItem(CLE_SESSION));
    if (session && session.token && new Date(session.expires_at) > new Date()) {
      return session;
    }
  } catch {
    // texte abîmé dans le navigateur : on fait comme si on n'était pas connecté
  }
  localStorage.removeItem(CLE_SESSION);
  return null;
}

function enregistrerSession(session) {
  localStorage.setItem(CLE_SESSION, JSON.stringify(session));
}

// Se déconnecter : l'API supprime la session (le jeton ne marchera plus), puis on l'oublie ici
async function seDeconnecter() {
  try {
    await fetch(`${API_URL}/auth/logout`, { method: "POST", headers: enTeteConnexion() });
  } catch {
    // API injoignable : on oublie quand même la session dans le navigateur
  }
  localStorage.removeItem(CLE_SESSION);
  window.location.href = "index.html";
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

// À appeler après une demande protégée : 401 = session absente, expirée ou fermée -> on se reconnecte
function verifierConnexion(reponse) {
  if (reponse.status === 401) {
    localStorage.removeItem(CLE_SESSION);
    alert("Ta session a expiré : reconnecte-toi.");
    window.location.href = "login.html";
    return false;
  }
  return true;
}

// "dans 7 h 42" : le temps qui reste avant la fin de la session
function tempsRestant(expiresAt) {
  const minutes = Math.max(0, Math.round((new Date(expiresAt) - new Date()) / 60000));
  return minutes >= 60 ? `${Math.floor(minutes / 60)} h ${String(minutes % 60).padStart(2, "0")}` : `${minutes} min`;
}

// Le petit bloc en haut à droite : « Se connecter » ou « eleve · élève · Se déconnecter »
// + cache tout ce qui a la classe "reserve-connecte" quand on est visiteur
function dessinerSession() {
  const session = lireSession();
  const zone = document.getElementById("session");
  const noms = { professeur: "professeur", eleve: "élève" };

  if (session) {
    zone.innerHTML = `
      <span class="badge-role" title="Session encore valable ${tempsRestant(session.expires_at)}">
        ${echapper(session.username)} · ${echapper(noms[session.role] ?? session.role)}
      </span>
      <button class="lien-bouton" onclick="seDeconnecter()">Se déconnecter</button>`;
  } else {
    zone.innerHTML = `<span class="badge-role visiteur">Visiteur</span> <a href="login.html">Se connecter</a>`;
  }
  document.body.classList.toggle("visiteur", !peutModifier());
}

// Au chargement de chaque page : on dessine tout de suite, puis on demande à l'API
// si la session existe toujours (elle a pu être fermée ailleurs, ou la base remise à zéro).
async function afficherSession() {
  dessinerSession();
  const session = lireSession();
  if (!session) {
    return;
  }
  try {
    const reponse = await fetch(`${API_URL}/auth/moi`, { headers: enTeteConnexion() });
    const moi = await reponse.json();
    if (moi.role === "visiteur") {          // l'API ne connaît plus cette session
      localStorage.removeItem(CLE_SESSION);
    } else {
      session.expires_at = moi.expires_at;   // l'heure de fin donnée par l'API fait foi
      enregistrerSession(session);
    }
  } catch {
    // API injoignable : on garde l'affichage tel quel
  }
  dessinerSession();
}

// Quand la session arrive à son terme pendant qu'on est sur la page, on repasse en visiteur
setInterval(() => {
  if (document.getElementById("session") && !lireSession() && !document.body.classList.contains("visiteur")) {
    dessinerSession();
  }
}, 60000);
