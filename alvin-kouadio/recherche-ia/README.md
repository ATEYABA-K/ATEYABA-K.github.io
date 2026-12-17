# R&D et adoption de l’IA dans l’Union européenne
Alvin Kouadio · étude du 17 décembre 2026

**Question.** Les économies qui consacrent une plus grande part de leur PIB à la recherche ont-elles davantage d’entreprises utilisatrices de l’IA ? L’association reste-t-elle visible à niveau initial d’usage comparable ?

## Démarrer

- Sur Mac ou téléphone, ouvrir `Tableau-IA.html` dans un navigateur. Les données sont intégrées. Choisir le mode ajusté, sélectionner un pays et modifier le périmètre. La sélection est exportable en CSV.
- Lire `Recherche-et-IA.pdf` pour la théorie, les tests et le protocole proposé en entreprise.
- Dans Excel en français, ouvrir `diagnostic.csv` (UTF-8, point-virgule et virgule décimale). Une ligne par pays. Pour retrouver les chiffres du rapport, calculer `=COEFFICIENT.CORRELATION(B2:B28;D2:D28)` et `=PENTE(D2:D28;B2:B28)`. Vérifier que les colonnes sont numériques.
- Avec Power BI Desktop récent sous Windows, extraire tout le dossier dans un chemin court, par exemple C:\IA. Ouvrir `PowerBI/Europe.pbip` puis **Actualiser**. En cas de demande, activer les formats de projet et de rapport amélioré dans les fonctionnalités en préversion. Le modèle importe les lignes par Power Query sans chemin externe. La page 1 présente les taux, les deux pentes et la corrélation. La page 2 compare les deux groupes de R&D en 2025 avec le seuil d’adoption 2026. Cliquer sur un pays isole ses valeurs et peut rendre les coefficients non calculables. Effacer la sélection pour revenir à l’ensemble.
- Le projet utilise le format PBIP, avec modèle TMSL, rapport PBIR et huit visuels. Les structures PBIR et les descripteurs ont été contrôlés avec les schémas de Microsoft. L’affichage, le moteur M et les mesures DAX restent à tester dans Power BI Desktop. Les pentes sont recalculées dans le HTML et dans le programme Python, indépendamment de ce logiciel. [Documentation Microsoft](https://learn.microsoft.com/power-bi/developer/projects/projects-overview).
- Pour recréer le rapport dans un autre classeur Power BI, coller `Lecture.m` dans l’éditeur avancé d’une requête vide nommée **Europe**. Créer une mesure à la fois avec `Mesures.dax`. Les valeurs sont déjà en unités de pourcentage. Seule la mesure « Part des pays au-dessus de 50 % » est une fraction.

## Interprétation et vérifications

Sur les 27 observations, la corrélation est de 0,759. L’écart d’adoption associé à un point de PIB de R&D passe de 8,34 points à 1,13 point après prise en compte du taux de 2024. L’intervalle ajusté est de −0,69 à 2,94. Le signe positif n’est pas une preuve de causalité. Le résultat ne mesure ni les profits ni la productivité.

1. Dans le dossier de l’étude, installer les dépendances avec `python3 -m pip install -r requirements.txt`.
2. Exécuter `python3 analyse.py` puis `python3 controles.py`. Le premier script réécrit uniquement les diagnostics et le fichier de résultats. L’autre vérifie la cohérence du millésime livré.
3. Dans `resultats.json`, les coefficients apparaissent dans l’ordre constante, R&D 2024, puis IA 2024 si elle figure dans le modèle. Exception : le modèle ne retenant que le niveau initial contient la constante et le taux 2024. Les intervalles HC3 utilisent la loi de Student. Les seuils 2026 donnent le tableau [[3,3],[1,20]]. Le test de Fisher est bilatéral.
4. Le rapport, les exemples HTML, les résultats attendus et les données de Power Query sont des copies figées. Pour une nouvelle vague, versionner le CSV, vérifier la nomenclature et les ruptures, réestimer les modèles et synchroniser chaque support avant publication. Le fichier `PowerBI/Europe.SemanticModel/model.bim` contient la requête exécutée. `Lecture.m` et `Mesures.dax` sont ses extraits lisibles.

## Définitions et collecte

Chaque ligne de `europe.csv` représente un pays identifié par le code Eurostat (EL pour la Grèce). UTF-8, séparateur virgule, décimales avec point. Les territoires hors UE, les agrégats et les totaux zone euro ont été écartés. Les lignes ont été rapprochées par pays puis codées et comparées à la liste des 27 membres. Aucun remplacement de valeur manquante. Les pays ont tous un poids de un.

| Champ | Mesure |
|---|---|
| rd24 | Dépenses intérieures de R&D, tous secteurs d’exécution, en % du PIB 2024. Tableau [4], vérifié contre [3] pour les extrêmes, le classement et les valeurs disponibles. |
| ia24 et ia25 | Part en % des entreprises couvertes utilisant au moins une technologie d’IA, et non la seule IA générative. Enquête TIC, 10 personnes ou plus, secteurs couverts par Eurostat. Les deux tableaux [6–7] concordent à deux décimales. Source commune [5]. |
| rd25_ge3 | 1 si la R&D atteint au moins 3 % du PIB en 2025, 0 sinon. Les six pays de [8] ont été codés. |
| ia26_gt50 | 1 si plus de la moitié des entreprises utilisent l’IA en 2026, 0 sinon. Les quatre pays de [9] ont été codés. Le zéro signifie « seuil non dépassé ». |
| Gain | IA 2025 moins IA 2024, en points de pourcentage. La liste des technologies peut varier entre enquêtes. |

L’ordre des dépenses du secteur des entreprises est retranscrit de la figure 4 de la publication Eurostat 2024 dans le programme Python. Les rangs sont indicatifs en cas d’égalité. L’étude repose sur une photographie datée. Les publications officielles en ligne peuvent être révisées. La note publiée le 15 décembre 2026 décrit le changement de nomenclature. Les deux seuils 2025–2026 sont étudiés à part.

## Sources
1. [Cohen et Levinthal (1989)](https://doi.org/10.2307/2233763) — Innovation and Learning: The Two Faces of R&D, The Economic Journal, 99, 569–596.
2. [Cohen et Levinthal (1990)](https://doi.org/10.2307/2393553) — Absorptive Capacity: A New Perspective on Learning and Innovation, ASQ, 35, 128–152.
3. [Eurostat · Dépenses de R&D](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/1203.pdf?v=8489142952455860) — rd_e_gerdtot, tous secteurs, % du PIB. Figure 4 pour l’ordre du seul secteur des entreprises.
4. [PiSpace · Tableau R&D 2024](https://data.pispace.eu/rankings/research-and-development-expenditure-eu) — Reprise Eurostat des intensités nationales à deux décimales. Extraction des 27 pays membres.
5. [Eurostat · Usage de l’IA](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/106920.pdf?v=1383188104890435) — isoc_eb_ai, E_AI_TANY. Vague 2025, comparaison avec 2024, figure 2.
6. [Web-Directory · Taux par pays](https://web-directory.net/en/insights/indicators/enterprises-using-ai/) — Tableau Eurostat 2021–2025. Colonnes 2024 et 2025 retenues, y compris les Pays-Bas.
7. [Create & Grow · Vérification croisée](https://createandgrow.com/research/ai-adoption-enterprises-europe/) — Seconde reprise d’Eurostat utilisée pour vérifier les 54 valeurs d’IA, sans source indépendante.
8. [Eurostat · Intensité de R&D 2025](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=R%26D_expenditure) — Pays au seuil de 3 % du PIB. Publication du 8 décembre 2026 et figure 2 de Statistics Explained.
9. [Eurostat · Adoption de l’IA 2026](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2) — 15 décembre 2026. isoc_e_aits, NACE rév. 2.1. Quatre pays au-dessus du seuil de 50 %.
10. [OCDE, BCG et INSEAD (2025)](https://doi.org/10.1787/f9ef33c3-en) — The Adoption of Artificial Intelligence in Firms, chapitre 3, tableau 3.4 et analyse associée.
11. [Brynjolfsson, Li et Raymond (2025)](https://academic.oup.com/qje/article/140/2/889/7990658) — Generative AI at Work, Quarterly Journal of Economics, 140(2), 889–942.

Données Eurostat réutilisées avec mention de la source. Calculs et visualisations propres à cette étude. Eurostat n’est pas responsable des conclusions.

