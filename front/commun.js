// =====================================================
//  Ce qui sert aux deux pages
// =====================================================

// L'adresse de notre API Flask
const API_URL = "http://localhost:8000";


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
