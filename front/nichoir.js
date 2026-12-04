// =====================================================
//  Page d'UN nichoir : sa dernière photo en direct + son carnet
//  Adresse de la page : nichoir.html?id=2
// =====================================================


// 1. Lire le numéro du nichoir dans l'adresse de la page
const parametres = new URLSearchParams(window.location.search);
const idNichoir = Number(parametres.get("id"));

const DELAI_RAFRAICHISSEMENT = 5000;   // on redemande les photos toutes les 5 secondes

let nichoirActuel = null;  // le nichoir affiché (sert pour le modifier)
let idsDejaVus = null;     // les photos déjà affichées (pour repérer les nouvelles)
let derniereListe = "";    // pour ne pas tout redessiner si rien n'a changé


// 2. LIRE : le nom et le lieu du nichoir
async function chargerNichoir() {
  // On prend la liste de tous les nichoirs et on cherche le bon.
  const reponse = await fetch(`${API_URL}/nichoirs`);
  const nichoirs = await reponse.json();
  const nichoir = nichoirs.find(n => n.id === idNichoir);

  if (!nichoir) {
    document.getElementById("nom").textContent = "Nichoir introuvable";
    return false;
  }

  nichoirActuel = nichoir;
  document.getElementById("numero").textContent = `Nichoir n° ${nichoir.id}`;
  document.getElementById("nom").textContent = nichoir.name;
  document.getElementById("lieu").textContent = `Lieu : ${nichoir.location ?? "inconnu"}`;
  document.title = `Les Ailes de l'École · ${nichoir.name}`;
  return true;
}


// 3. LIRE : les photos de ce nichoir
async function chargerPhotos() {
  const reponse = await fetch(`${API_URL}/photos?nichoir_id=${idNichoir}`);
  const photos = await reponse.json();

  document.getElementById("nb-photos").textContent = photos.length;

  if (photos.length === 0) {
    derniereListe = "";
    document.getElementById("derniere-visite").textContent = "Aucune visite pour l'instant.";
    document.getElementById("derniere-photo").innerHTML =
      `<div class="cadre"><div class="photo"></div><p class="legende">On attend le premier oiseau…</p></div>`;
    document.getElementById("carnet").innerHTML =
      `<p class="vide">Le carnet est encore vide.</p>`;
    return;
  }

  // La photo la plus récente est la première de la liste
  document.getElementById("derniere-visite").textContent =
    `Dernière visite ${ilYa(photos[0].taken_at)}`;

  // Si la liste n'a pas changé, on ne redessine rien
  const signature = photos.map(photo => photo.id).join(",");
  if (signature === derniereListe) {
    return;
  }
  derniereListe = signature;

  // Au premier chargement, aucune photo n'est "nouvelle"
  const premierChargement = idsDejaVus === null;
  if (premierChargement) {
    idsDejaVus = new Set();
  }

  afficherDernierePhoto(photos[0], estNouvelle(photos[0], premierChargement));
  afficherCarnet(photos.slice(1), premierChargement);
}


// Une photo est "nouvelle" si on ne l'avait encore jamais affichée
function estNouvelle(photo, premierChargement) {
  const nouvelle = !premierChargement && !idsDejaVus.has(photo.id);
  idsDejaVus.add(photo.id);
  return nouvelle;
}


// 4. La dernière photo, en grand
function afficherDernierePhoto(photo, nouvelle) {
  let tampon = "";
  if (nouvelle) {
    tampon = `<p class="tampon">Nouveau !</p>`;
  }

  document.getElementById("derniere-photo").innerHTML = `
    <div class="cadre">
      ${htmlPhoto(photo)}
      ${tampon}
      <p class="legende">${echapper(photo.species ?? "Espèce inconnue")}</p>
      <p class="statut">${echapper(formaterDate(photo.taken_at))}</p>
      <button class="bouton petit danger reserve-connecte" onclick="supprimerPhoto(${Number(photo.id)})">Supprimer</button>
    </div>
  `;
}


// 5. Les autres photos, en fiches d'observation
function afficherCarnet(photos, premierChargement) {
  const carnet = document.getElementById("carnet");

  if (photos.length === 0) {
    carnet.innerHTML = `<p class="vide">Pas encore d'autres photos dans le carnet.</p>`;
    return;
  }

  carnet.innerHTML = "";
  for (const photo of photos) {
    let tampon = "";
    if (estNouvelle(photo, premierChargement)) {
      tampon = `<p class="tampon">Nouveau !</p>`;
    }

    carnet.innerHTML += `
      <article class="fiche cadre">
        ${htmlPhoto(photo)}
        ${tampon}
        <h3>${echapper(photo.species ?? "Espèce inconnue")}</h3>
        <p>${echapper(formaterDate(photo.taken_at))}</p>
        <button class="bouton petit danger reserve-connecte" onclick="supprimerPhoto(${Number(photo.id)})">Supprimer</button>
      </article>
    `;
  }
}


// 6. Tout recharger, et afficher l'état de la connexion
async function rafraichir() {
  const statut = document.getElementById("statut");
  try {
    const existe = await chargerNichoir();
    if (existe) {
      await chargerPhotos();
    }
    statut.textContent = `Mis à jour à ${new Date().toLocaleTimeString("fr-BE")}`;
    statut.classList.remove("erreur");
  } catch (erreur) {
    statut.textContent = "API injoignable : as-tu lancé « python run.py » dans le dossier back ?";
    statut.classList.add("erreur");
    console.error(erreur);
  }
}


// =====================================================
//  CRÉER : EXEMPLE COMPLET d'envoi d'un fichier (POST)
//  Sers-t'en de modèle pour les missions.
// =====================================================
async function ajouterPhoto(evenement) {
  evenement.preventDefault();   // empêche la page de se recharger

  // a. FormData prend tous les champs du formulaire (le fichier "photo" et "species")
  const donnees = new FormData(evenement.target);
  donnees.append("nichoir_id", idNichoir);   // on ajoute le numéro du nichoir

  // b. On appelle l'API
  const reponse = await fetch(`${API_URL}/photos`, {
    method: "POST",
    headers: enTeteConnexion(),   // le jeton de connexion (pas de Content-Type : FormData s'en charge)
    body: donnees,
  });

  // c. On regarde la réponse
  if (!verifierConnexion(reponse)) {
    return;
  }
  if (reponse.ok) {
    evenement.target.reset();   // vide le formulaire
    rafraichir();               // la nouvelle photo apparaît
  } else {
    const erreur = await reponse.json();
    alert(erreur.error);
  }
}

document.getElementById("form-photo").addEventListener("submit", ajouterPhoto);


// =====================================================
//  MISSION 1 : supprimer une photo   (route : DELETE /photos/<id>)
// =====================================================
async function supprimerPhoto(idPhoto) {
  if (!confirm("Supprimer cette photo ?")) {
    return;   // l'utilisateur a cliqué sur "Annuler"
  }

  const reponse = await fetch(`${API_URL}/photos/${idPhoto}`, {
    method: "DELETE",
    headers: enTeteConnexion(),
  });
  if (!verifierConnexion(reponse)) {
    return;
  }

  if (reponse.ok) {
    rafraichir();
  } else {
    alert("La photo n'a pas pu être supprimée.");
  }
}


// =====================================================
//  MISSION 2 : supprimer le nichoir   (route : DELETE /nichoirs/<id>)
// =====================================================
async function supprimerNichoir() {
  if (!confirm("Supprimer ce nichoir et toutes ses photos ?")) {
    return;
  }

  const reponse = await fetch(`${API_URL}/nichoirs/${idNichoir}`, {
    method: "DELETE",
    headers: enTeteConnexion(),
  });
  if (!verifierConnexion(reponse)) {
    return;
  }

  if (reponse.ok) {
    window.location.href = "index.html";   // le nichoir n'existe plus : retour à l'accueil
  } else {
    alert("Le nichoir n'a pas pu être supprimé.");
  }
}


// =====================================================
//  MISSION 3 : modifier le nichoir   (route : PUT /nichoirs/<id>)
// =====================================================
async function modifierNichoir() {
  // prompt() ouvre une petite fenêtre pour taper du texte (null si "Annuler")
  const nouveauNom = prompt("Nouveau nom du nichoir :", nichoirActuel.name);
  if (nouveauNom === null) {
    return;
  }
  const nouveauLieu = prompt("Nouveau lieu :", nichoirActuel.location ?? "");
  if (nouveauLieu === null) {
    return;
  }

  const reponse = await fetch(`${API_URL}/nichoirs/${idNichoir}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json", ...enTeteConnexion() },
    body: JSON.stringify({ name: nouveauNom, location: nouveauLieu }),
  });
  if (!verifierConnexion(reponse)) {
    return;
  }

  if (reponse.ok) {
    rafraichir();
  } else {
    const erreur = await reponse.json();
    alert(erreur.error);
  }
}


// =====================================================
//  BONUS : le direct vidéo du Raspberry
//  Le guide de A à Z : front/BONUS_DIRECT.md
// =====================================================
// L'adresse du direct actuellement branché ("" = aucun).
// Pourquoi la garder ? Pour ne PAS recharger l'image si rien n'a changé (sinon le direct clignote).
let fluxActuel = "";

async function afficherFlux() {
  const video = document.getElementById("flux-video");     // la balise <img> du direct
  const statut = document.getElementById("flux-statut");   // le petit texte en dessous

  // 1. On demande à l'API l'adresse du direct de CE nichoir (le Raspberry l'y a annoncée)
  let adresse = "";
  try {
    const reponse = await fetch(`${API_URL}/nichoirs`);
    const nichoirs = await reponse.json();
    const nichoir = nichoirs.find(n => n.id === idNichoir);
    adresse = adresseSure(nichoir?.flux_url ?? "");   // seulement http:// ou https://
  } catch {
    return;   // API injoignable : on garde l'affichage actuel, on réessaiera dans 1 minute
  }

  // 2. Rien n'a changé depuis la dernière fois : on ne touche à rien
  if (adresse === fluxActuel) {
    return;
  }
  fluxActuel = adresse;

  // 3. Pas de direct annoncé pour ce nichoir
  if (!adresse) {
    video.hidden = true;
    video.removeAttribute("src");
    statut.textContent = "Pas de caméra en direct pour ce nichoir.";
    statut.classList.remove("erreur");
    return;
  }

  // 4. Si l'image ne charge pas (Raspberry éteint, script arrêté…)
  video.onerror = () => {
    video.hidden = true;
    statut.textContent = "Direct coupé : 5_flux_video.py tourne-t-il sur le Raspberry ?";
    statut.classList.add("erreur");
    fluxActuel = "";   // on réessaiera à la prochaine vérification
  };

  // 5. On branche le flux : le navigateur affiche les images au fur et à mesure
  video.src = adresse;
  video.hidden = false;
  statut.textContent = `En direct depuis ${adresse}`;
  statut.classList.remove("erreur");
}


// 7. C'est parti : une première fois, puis toutes les 5 secondes
afficherSession();
rafraichir();
setInterval(rafraichir, DELAI_RAFRAICHISSEMENT);
afficherFlux();                        // le direct : tout de suite…
setInterval(afficherFlux, DELAI_FLUX);  // … puis toutes les minutes (si le Raspberry change d'adresse)
