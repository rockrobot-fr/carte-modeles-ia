# Carte des modèles IA 2026 — jeu de données

Cartographie publique des **modèles de base 2026** (poids ouverts, propriétaires de référence, annoncés) par organisation : laboratoire, entreprise ou fournisseur d'inférence. Un feature GeoJSON = une organisation ; les modèles de base sont imbriqués (famille, catégorie, date, paramètres, licence exacte, niveau d'accès, notes matériel) avec leurs sources primaires et leur date de vérification.

**Visualisation interactive** : <https://www.rockrobot.fr/pages/carte-modeles-ia.html> — le widget du site Rock Robot charge ce fichier directement depuis ce dépôt.

## Contenu

| Fichier | Rôle |
|---|---|
| `carte-modeles-ia.geojson` | Le jeu de données (GeoJSON RFC 7946). |
| `gen-carte-geojson.py` | Générateur : les entrées (organisations, modèles, sources) vivent dans le script ; `python3 gen-carte-geojson.py` régénère le GeoJSON à la racine. |

## Proposer une évolution

Ouvrez une **issue** : modèle manquant, licence erronée, catégorie à créer, coordonnée incorrecte… Chaque entrée est adossée à une source primaire vérifiée (URL + date de vérification) — joignez la source à votre demande.

## Critères d'inclusion

- Modèles **de base** 2026 — exclus : fine-tunes communautaires, quantifications, dérivés.
- Trois niveaux d'accès : `open` (poids téléchargeables), `closed` (API propriétaires de référence), `pending` (annoncés, poids promis mais non publiés).
- Exception : la catégorie « World model » retient quelques références 2025 (écosystème jeune).

## Licence

Données : [CC BY 4.0](LICENSE) — réutilisables avec mention de la source (Rock Robot).