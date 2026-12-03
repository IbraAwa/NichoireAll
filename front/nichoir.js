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
      <p class="legende">${photo.species ?? "Espèce inconnue"}</p>
      <p class="statut">${formaterDate(photo.taken_at)}</p>
      <button class="bouton petit danger" onclick="supprimerPhoto(${photo.id})">Supprimer</button>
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
        <h3>${photo.species ?? "Espèce inconnue"}</h3>
        <p>${formaterDate(photo.taken_at)}</p>
        <button class="bouton petit danger" onclick="supprimerPhoto(${photo.id})">Supprimer</button>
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
    body: donnees,
  });

  // c. On regarde la réponse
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
//  Le bouton « Supprimer » sous chaque photo appelle cette fonction.
// =====================================================
async function supprimerPhoto(idPhoto) {
  if (!confirm("Supprimer cette photo ?")) {
    return;   // déjà fait : l'utilisateur a cliqué sur "Annuler"
  }

  // TODO 1 : appeler l'API avec la méthode DELETE et garder la réponse :
  //          const reponse = await fetch(`${API_URL}/photos/${idPhoto}`, { method: "DELETE" });

  // TODO 2 : si reponse.ok est vrai -> rafraichir();   (la photo disparaît de la page)
  //          sinon                  -> alert("La photo n'a pas pu être supprimée.");

  alert("Mission 1 à coder : la fonction supprimerPhoto() dans front/nichoir.js");   // <- à effacer
}


// =====================================================
//  MISSION 2 : supprimer le nichoir   (route : DELETE /nichoirs/<id>)
//  Le bouton « Supprimer le nichoir » appelle cette fonction.
// =====================================================
async function supprimerNichoir() {
  if (!confirm("Supprimer ce nichoir et toutes ses photos ?")) {
    return;
  }

  // TODO 1 : appeler l'API : DELETE sur `${API_URL}/nichoirs/${idNichoir}`
  //          (regarde ta mission 1 : c'est presque pareil)

  // TODO 2 : si c'est ok, le nichoir n'existe plus : on retourne à l'accueil avec
  //          window.location.href = "index.html";
  //          sinon -> un alert() pour prévenir que ça n'a pas marché

  alert("Mission 2 à coder : la fonction supprimerNichoir() dans front/nichoir.js");   // <- à effacer
}


// =====================================================
//  MISSION 3 : modifier le nichoir   (route : PUT /nichoirs/<id>)
//  Le bouton « Modifier le nichoir » appelle cette fonction.
// =====================================================
async function modifierNichoir() {
  // Déjà fait : prompt() ouvre une petite fenêtre pour taper du texte (null si "Annuler")
  const nouveauNom = prompt("Nouveau nom du nichoir :", nichoirActuel.name);
  if (nouveauNom === null) {
    return;
  }
  const nouveauLieu = prompt("Nouveau lieu :", nichoirActuel.location ?? "");
  if (nouveauLieu === null) {
    return;
  }

  // TODO 1 : appeler l'API en PUT, en envoyant du JSON.
  //          Modèle : la fonction ajouterNichoir() dans front/nichoirs.js (même chose, avec POST)
  //          - l'adresse : `${API_URL}/nichoirs/${idNichoir}`
  //          - method: "PUT"
  //          - headers: { "Content-Type": "application/json" }
  //          - body: JSON.stringify({ name: nouveauNom, location: nouveauLieu })

  // TODO 2 : si reponse.ok -> rafraichir();   (le nouveau nom s'affiche)
  //          sinon -> lire l'erreur et l'afficher :
  //                   const erreur = await reponse.json();
  //                   alert(erreur.error);

  alert("Mission 3 à coder : la fonction modifierNichoir() dans front/nichoir.js");   // <- à effacer
}


// =====================================================
//  BONUS : le direct vidéo du Raspberry
//  Le guide de A à Z : front/BONUS_DIRECT.md
//  La section HTML (nichoir.html) et le style (style.css) sont déjà faits.
// =====================================================
function afficherFlux() {
  const video = document.getElementById("flux-video");     // la balise <img> du direct
  const statut = document.getElementById("flux-statut");   // le petit texte en dessous

  // TODO 1 : chercher l'adresse du flux de CE nichoir dans FLUX_VIDEO (commun.js)
  //          const adresse = FLUX_VIDEO[idNichoir];

  // TODO 2 : pas d'adresse pour ce nichoir (undefined) ?
  //          -> on garde le message « Pas de caméra en direct… » et on s'arrête : return;

  // TODO 3 : prévoir la panne AVANT de brancher le flux : si l'image ne charge pas,
  //          video.onerror = () => { … } doit : cacher la vidéo (video.hidden = true),
  //          écrire « Direct coupé : 5_flux_video.py tourne-t-il sur le Raspberry ? » dans statut,
  //          et ajouter la classe "erreur" au statut (statut.classList.add("erreur")).

  // TODO 4 : brancher le flux : video.src = adresse;  puis  video.hidden = false;
  //          et écrire dans statut : `En direct depuis ${adresse}`
}


// 7. C'est parti : une première fois, puis toutes les 5 secondes
rafraichir();
setInterval(rafraichir, DELAI_RAFRAICHISSEMENT);
afficherFlux();   // une seule fois : le flux vidéo, lui, ne s'arrête jamais
