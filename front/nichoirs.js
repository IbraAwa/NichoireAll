// =====================================================
//  Page d'accueil : la liste de tous les nichoirs
//  Routes appelées : GET /nichoirs, GET /photos, POST /nichoirs
// =====================================================


// 1. Écrire la date du jour en haut de la page
const aujourdhui = new Date().toLocaleDateString("fr-BE", { day: "numeric", month: "long" });
document.getElementById("date-du-jour").textContent = `Carnet du ${aujourdhui}`;


// 2. LIRE : charger les données et afficher une fiche par nichoir
async function chargerPage() {
  const statut = document.getElementById("statut");

  try {
    // On demande les nichoirs...
    const reponseNichoirs = await fetch(`${API_URL}/nichoirs`);
    const nichoirs = await reponseNichoirs.json();

    // ... et toutes les photos
    const reponsePhotos = await fetch(`${API_URL}/photos`);
    const photos = await reponsePhotos.json();

    const liste = document.getElementById("liste-nichoirs");
    liste.innerHTML = "";

    for (const nichoir of nichoirs) {
      // Les photos arrivent de la plus récente à la plus ancienne :
      // la première photo de ce nichoir est donc sa dernière visite.
      const dernierePhoto = photos.find(photo => photo.nichoir_id === nichoir.id);

      let image = `<div class="photo"></div>`;          // l'oiseau dessiné par défaut
      let derniereVisite = "Pas encore de visite";
      if (dernierePhoto) {
        image = htmlPhoto(dernierePhoto);
        derniereVisite = `Dernière visite ${ilYa(dernierePhoto.taken_at)}`;
      }

      liste.innerHTML += `
        <a class="fiche cadre" href="nichoir.html?id=${Number(nichoir.id)}">
          ${image}
          <p class="numero">NICHOIR N° ${Number(nichoir.id)}</p>
          <h3>${echapper(nichoir.name)}</h3>
          <p>Lieu : ${echapper(nichoir.location ?? "inconnu")}</p>
          <p>${Number(nichoir.photo_count)} photo(s) · ${derniereVisite}</p>
        </a>
      `;
    }

    if (nichoirs.length === 0) {
      liste.innerHTML = `<p class="vide">Aucun nichoir recensé pour l'instant.</p>`;
    }

    statut.textContent = "";
  } catch (erreur) {
    statut.textContent = "API injoignable : as-tu lancé « python run.py » dans le dossier back ?";
    statut.classList.add("erreur");
    console.error(erreur);
  }
}


// 3. CRÉER : EXEMPLE COMPLET d'envoi de données en JSON (POST)
//    Sers-t'en de modèle pour la mission 3 (modifier un nichoir).
async function ajouterNichoir(evenement) {
  evenement.preventDefault();   // empêche la page de se recharger

  // a. On prépare les données à envoyer
  const nichoir = {
    name: document.getElementById("nom").value,
    location: document.getElementById("lieu").value,
  };

  // b. On appelle l'API
  const reponse = await fetch(`${API_URL}/nichoirs`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...enTeteConnexion() },   // JSON + le jeton de connexion
    body: JSON.stringify(nichoir),                       // objet JS -> texte JSON
  });

  // c. On regarde la réponse
  if (!verifierConnexion(reponse)) {
    return;
  }
  if (reponse.ok) {
    evenement.target.reset();   // vide le formulaire
    chargerPage();              // recharge la liste
  } else {
    const erreur = await reponse.json();
    alert(erreur.error);
  }
}

document.getElementById("form-nichoir").addEventListener("submit", ajouterNichoir);


// 4. C'est parti
afficherSession();
chargerPage();
