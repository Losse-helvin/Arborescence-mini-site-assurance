# Audit du mini-site Comparateur Pro

**Date :** 15 décembre 2026
**Périmètre :** les 111 routes de la colonne E du classeur `Arborescence mini site assurance.xlsx`, les parcours de l’onglet « Parcours par besoin », les pages générées, leur navigation et les feuilles CSS/JS partagées.

## Synthèse

- Les **111 URL** sont présentes une fois chacune, dans le même ordre et avec les mêmes slugs que la colonne E. Les quatre pages de démonstration préexistantes n’ont pas été réécrites.
- Les liens internes, ancres, ressources, canoniques, fils d’Ariane et entrées hiérarchiques du méga-menu ont passé les contrôles automatisés.
- Les **4 LP SEA** de la colonne J et les **2 LP SEA renseignées** dans « Parcours par besoin » conservent leurs URL complètes et leurs paramètres.
- Deux défauts d’accessibilité visuelle ont été trouvés dans des états interactifs et corrigés dans la CSS : le succès simulé du formulaire et les indicateurs de focus clavier.
- La cohérence statique avec le parti pris « cahier de comparaison » est bonne : encre, papier crème, jaune, règles franches, grilles et annotations mono sont partagés par les pages.
- **La mise en page réelle à 360 px reste à confirmer dans un navigateur** : aucun moteur Chromium/Firefox ni Playwright n’était disponible. La règle de compactage du bandeau est en place, mais ce rapport ne prétend pas à une validation visuelle mobile.

## Résultats par critère

| Critère | Résultat | Vérification |
|---|---|---|
| 1. URL de la colonne E | **Conforme** | 111/111, sans doublon ni modification de slug ; `urls-check.csv` et `sitemap.xml` ont chacun les 111 URL exactes. |
| 2. Liens, fils d’Ariane et méga-menu | **Conforme** | Liens internes et fragments valides ; les 110 pages hors accueil apparaissent dans le menu avec leur parent attendu ; les fils d’Ariane suivent la chaîne des parents. L’identifiant Glossaire est bien `conseils-glossaire`, route `/conseils/glossaire`. |
| 3. LP SEA et parcours par besoin | **Conforme** | 4/4 LP de la colonne J et 2/2 LP de raccourcis retrouvées à l’identique, paramètres compris ; les 13 destinations de raccourci correspondent à l’arborescence. Le CTA d’un bloc LP reprend le CTA de la page source. |
| 4. Contraste, mobile et texte sur fond gris | **Conforme après corrections pour les états vérifiés ; mobile non certifié visuellement** | Paires de couleurs statiques contrôlées au-dessus de 4,5:1 ; aucune surface grise n’est utilisée comme fond de texte dans le système actif. Le contrôle visuel à 360 px reste ouvert faute de navigateur. |
| 5. Design « cahier de comparaison » | **Cohérent** | Palette, typographies Outfit/IBM Plex Mono, angles droits, filets et modules de comparaison sont communs aux routes via `css/tokens.css`, `css/base.css` et `css/components.css`. |

## Anomalies par gravité

### Bloquants — corrigés

1. **État de succès du formulaire : contraste insuffisant.** Le titre de confirmation héritait de la couleur encre sur un panneau encre ; le badge jaune recevait également un texte jaune ; le bouton « Modifier ma demande » conservait son texte et sa bordure encre sur fond sombre. Le code qui crée cet état se trouve dans `js/app.js` (fonction `showLeadSuccess`) et ses styles dans `css/components.css`.
   **Correction :** titre papier sur encre, texte encre sur le badge jaune, bouton clair avec bordure claire, état survolé contrasté et focus jaune. Rapports calculés après correction : titre 16,17:1 ; badge 13,31:1 ; texte du bouton 16,17:1 ; focus 13,31:1.

2. **Indicateurs de focus clavier peu ou pas visibles sur certaines surfaces.** Le focus générique encre se confondait avec les barres sombres ; les onglets du méga-menu avaient un contour jaune sur papier grège/jaune, donc peu distinct. Fichiers concernés : `css/tokens.css`, `css/base.css`, `css/components.css`.
   **Correction :** contour jaune sur les surfaces sombres (barre supérieure, accès directs, pied de page, clôture et panneau de succès) ; contour encre sur les onglets clairs/jaunes. Rapports calculés : jaune/encre 13,31:1 ; encre/papier-2 14,80:1 ; encre/jaune 13,31:1.

### Importants — à confirmer

- **Rendu mobile à 360 px non vérifié dans un navigateur réel.** Les règles responsive et la réduction du bandeau sous 380 px sont présentes dans `css/base.css` et `css/components.css`, et les composants prévoient le repli des grilles ainsi que le défilement horizontal des tableaux et du menu. Sans moteur de rendu, l’absence de débordement et l’apparence effective ne peuvent pas être attestées. **Action restante :** vérifier l’accueil, une page de contenu, le formulaire et le méga-menu à 360 px avant mise en production.

### Mineurs — sans impact constaté sur les 111 pages

- La variante CSS `.section--ink` n’est utilisée par aucune des 111 pages générées. Dans `css/base.css`, la règle générique `.section p, .section li` vient après la règle de cette variante avec une spécificité équivalente ; si la variante sombre était réutilisée, elle pourrait rétablir un texte encre sur fond encre. Aucun rendu audité n’emploie cette classe ; elle n’a donc pas été modifiée dans le cadre limité aux blocages confirmés.

## Contrôles exécutés

- Contrat de génération en mémoire : `python3 tools/build.py --check-templates` (111 rendus, aucun fichier existant réécrit).
- Vérifications Python/JavaScript : `python3 -m py_compile tools/build.py tools/build_data.py tools/preview_server.py`, `node --check js/app.js` et `git diff --check`.
- Contrôle des fichiers et des métadonnées : 111 pages HTML ; un H1, un canonical et un titre unique par page ; identifiants HTML uniques ; liens internes, ancres et ressources locales sans cible cassée.
- Contrôle du serveur d’aperçu : les 111 URL sources répondent 200 ; une variante avec slash terminal non déclarée, `/assurances/`, répond 404 plutôt que d’être normalisée.
- Contraste calculé sur les paires statiques usuelles : minimum relevé 5,57:1 pour le placeholder `#6a6255` sur papier `#faf6ec` ; 6,54:1 pour le texte discret `#544d42` sur papier-2 `#ebe3d3`. Ces chiffres complètent les états sombres corrigés ci-dessus ; ils ne remplacent pas un audit de styles calculés dans un navigateur.
