# Défi EROOM (Nuit de l'Info)

Site statique dont chaque page visitée pèse au plus les 2/3 de la précédente.

- **Seuil minimal :** 20 Ko (1 Ko = 1000 octets).
- **Mesure :** taille du HTML (CSS et JavaScript intégrés) + tailles des images affichées. En-têtes HTTP exclus ; un fichier repris du cache est compté quand même.
- **Méthode :** un script intégré à chaque page choisit pour chaque image la plus grande version qui tient dans le budget, sinon affiche son texte. Le texte de la page n'est jamais retiré.
- **Première page :** aucun budget, aucun contenu ajouté pour la gonfler.
- **Limites :** JavaScript requis (sans lui, ni images ni compteur). Le suivi est propre à l'onglet. La taille de chaque image est inscrite dans le HTML : `images.py` la met à jour.

## Images
Déposer les sources dans `originals/` puis lancer `python images.py`.

## Lancer
    python -m http.server 8000
puis ouvrir http://localhost:8000
