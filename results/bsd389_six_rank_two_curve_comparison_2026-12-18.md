# 389a1 et cinq autres courbes elliptiques de rang deux

**Note comparative — 18 décembre 2026.** Source théorique : manuscrit *Exact determinant correspondences for the elliptic curve 389a1*, version du 12 décembre 2026, §§1 et 3. Source numérique : fichiers publics Cremona ecdata.

## Résultat principal

Le facteur **40** pour les hauteurs et le facteur **1600 = 40²** pour le déterminant sont propres au degré de la paramétrisation de 389a1, non au rang deux en général. La règle de transport **d pour le couplage, d² pour le déterminant de rang deux** est générale. Dans cet échantillon, les degrés vont de 28 à 88 ; le déterminant transporté dépend aussi fortement du régulateur initial.

Les six quotients BSD corrigés des facteurs de torsion et de Tamagawa sont numériquement proches de 1. Ce constat n’est ni une preuve BSD, ni une détermination indépendante de Sha.

## 1. Sélection et jointure

Les cinq courbes suggérées ont toutes les données nécessaires : **433a1, 446d1, 563a1, 571b1, 643a1**. Aucun remplacement n’a été nécessaire. Les six courbes, y compris 389a1, ont rang 2 et torsion rationnelle triviale.

Les trois fichiers ont été téléchargés directement par HTTP puis joints sur le triplet **(conducteur, classe Cremona, numéro)**, et non sur le conducteur seul. Les 64 687 lignes de chaque fichier ont ici été effectivement recomptées ; les clés sont uniques et les trois ensembles de clés coïncident. Pour les six courbes, les coefficients de Weierstrass concordent ; rangs et torsion concordent entre les sources qui les indiquent. Les douze générateurs publiés ont été vérifiés sur leurs équations, sans recalculer leur saturation ni leurs hauteurs.

## 2. Conventions : transporter le déterminant sans changer BSD

Pour une paramétrisation π de degré d, le §3 emploie π_*π^*=[d] et la métrique de hauteur associée à **2Θ** sur le Jacobien :

\[
\langle\pi^*P,\pi^*Q\rangle_{J,2\Theta}=d\langle P,Q\rangle_E,
\qquad D_E:=\det(\langle\pi^*P_i,\pi^*P_j\rangle)=d^2R_E.
\]

Ce déterminant porte sur les images de la base choisie de E(ℚ) libre. Il ne prétend pas être le régulateur d’un réseau image saturé dans J(ℚ). Il reprend la normalisation du régulateur ecdata compatible avec le manuscrit : hauteur de degré deux h_x(P)=lim 4⁻ⁿh(x(2ⁿP)), couplage obtenu par polarisation avec division par 2, et métrique 2Θ. Remplacer h_x par h_x/2 diviserait chaque entrée par 2 et le régulateur de rang deux par **4** ; il faudrait adapter simultanément les autres normalisations.

Nous notons **A=L″(E,1)/2!** : la colonne `L1` de `allbsd` contient déjà la dérivée normalisée par la factorielle. Avec T=|E(ℚ)_tors| et C=∏ₚ cₚ aux places finies, BSD prédit

\[
 A=\Omega R C\,|\Sha|/T^2,
 \qquad \Xi=\frac{A}{\Omega R},\qquad Q_{\rm BSD}=\frac{AT^2}{\Omega R C}.
\]

Ainsi Ξ devrait valoir C|Sha|/T² et Q_BSD devrait valoir |Sha|. La période **Ω=∫E(ℝ)|ω_min| inclut toutes les composantes réelles** ; il ne faut pas multiplier à nouveau par un facteur à l’infini.

Les discriminants minimaux, dans l’ordre du tableau, sont **389, −433, 892, −563, −571, −643**. Il y a donc deux composantes réelles pour 389a1 et 446d1 et une pour les autres. Un calcul indépendant des périodes par intégrales elliptiques complètes, à partir des modèles minimaux, retrouve les six valeurs ecdata à environ 10⁻¹⁵ en erreur relative. Ce contrôle numérique valide la lecture de la convention, mais ne certifie pas des intervalles.

Pour 389a1, T=C=1 ; la forme visée au §3, avec l’ordre de Sha attendu égal à 1, est A=ΩD_E/1600. L’ordre 1 de Sha n’est pas établi par ce calcul. En général, elle s’écrit **A=Ω(D_E/d²)C|Sha|/T²**. La substitution D_E=d²R ne renforce pas cette égalité.

## 3. Les six courbes

| Courbe | d | d² | R | d²R | A = L''(1)/2! | C | Ξ | Q BSD |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| 389a1 | 40 | 1600 | 0.152460178 | 243.936285 | 0.759316500 | 1 | 1.000000000 | 1.000000000 |
| 433a1 | 28 | 784 | 0.224694163 | 176.160224 | 0.947020781 | 1 | 1.000000000 | 1.000000000 |
| 446d1 | 88 | 7744 | 0.097343098 | 753.824948 | 0.940282605 | 2 | 2.000000000 | 1.000000000 |
| 563a1 | 52 | 2704 | 0.219229004 | 592.795226 | 1.134555917 | 1 | 1.000000000 | 1.000000000 |
| 571b1 | 48 | 2304 | 0.177253140 | 408.391235 | 0.903160517 | 1 | 1.000000000 | 1.000000000 |
| 643a1 | 32 | 1024 | 0.229179622 | 234.679932 | 1.148261737 | 1 | 1.000000000 | 1.000000000 |

Les chiffres affichés sont arrondis ; les décimales publiées et les formules non arrondies sont dans le classeur. **446d1 est le seul cas avec C=2** ; les cinq autres ont C=1. Pour toutes, T=1 et la colonne Sha analytique publiée vaut 1,00000000000000. Le quotient brut Ξ≈2 pour 446d1 n’est donc pas une anomalie : c’est le facteur de Tamagawa.

## 4. Ce qui distingue 389a1

- **389a1 n’est extrémale ni pour d ni pour d²R.** Elle a d=40 et d²R≈243,936285 ; 433a1 a d=28 et d²R≈176,160224, tandis que 446d1 a d=88 et d²R≈753,824948.
- **Un grand degré n’implique pas un grand régulateur.** 446d1 a le degré maximal de la sélection, mais le régulateur minimal, R≈0,0973431. Son d²R est environ 3,09 fois celui de 389a1.
- **Le degré ne classe pas le terme dominant.** 643a1 a d=32, inférieur à 40, mais A≈1,148262, supérieur à A(389a1)≈0,759317. Son régulateur est aussi plus grand, R≈0,229180 contre 0,152460.
- **Le facteur 1600 a une explication géométrique, pas une fonction de dénominateur BSD.** Les autres facteurs sont 784, 7744, 2704, 2304 et 1024. Aucun de ces entiers ne fournit à lui seul une assertion d’intégralité sur d²Ξ ou d²Q.

![Facteurs modulaires](facteurs_modulaires.png)

*Figure 1 — Degré modulaire et carré du degré. Orange : 389a1. Les ordonnées des deux panneaux ont des échelles distinctes.*

![Régulateurs et comparaison BSD](regulateurs_et_bsd.png)

*Figure 2 — Régulateur initial, déterminant transporté et terme dominant. Le trait noir indique ΩRC/T² ; sa superposition aux barres A est seulement numérique.*

## 5. Portée et précision

Le quotient Q_BSD a été recalculé à partir de A, Ω, R, C et T, sans utiliser la colonne Sha comme entrée. Avec les décimales publiées et une arithmétique décimale de travail à 50 chiffres, les résidus Q−1 sont :

389a1 : -1.30e-15 ; 433a1 : +3.79e-16 ; 446d1 : +6.97e-16 ; 563a1 : -9.63e-16 ; 571b1 : -7.53e-16 ; 643a1 : +1.62e-15.

Ces écarts de quelques 10⁻¹⁵ sont de l’ordre des arrondis des données à environ 15 chiffres significatifs, et ne doivent pas être interprétés comme des différences entre courbes. Aucune borne rigoureuse ni certificat BSD n’est produit ici.

**Correction du classeur après confrontation à l’audit.** La colonne **R** de « Comparaison » affiche maintenant ces résidus à partir de la nouvelle feuille **Résidus décimaux**. Ils ont été formés en arithmétique rationnelle exacte sur les décimales finies de « Sources exactes », avant conversion décimale à 50 chiffres significatifs. Cela augmente la précision du calcul sur les nombres publiés, pas celle des invariants eux-mêmes. Les textes de Q et Q−1 sont des **instantanés externes datés**, non des formules de calcul multiprécision du tableur ; leur projection numérique est liée à la colonne R. Un contrôle de concordance signale les modifications de la ligne source ou des entrées numériques : les instantanés doivent alors être régénérés.

La formule originale `=Q2-1` et ses analogues sont conservées en colonne **Z**, étiquetée « moteur tableur, indicatif ». Leurs valeurs mises en cache peuvent être nulles, même quand le résidu décimal source est non nul. Ces zéros ne signifient donc pas une égalité exacte.

La **Sha analytique** d’ecdata est obtenue à partir des mêmes invariants via le quotient BSD : la retrouver n’est pas une validation indépendante de la conjecture. Les entrées de la comparaison — notamment rangs, régulateurs et degrés — restent celles d’ecdata. Les périodes des six courbes disposent du contrôle indépendant décrit ci-dessus.

La nouvelle feuille **Statut des données** distingue les identités exactes, les conventions, les données reprises, les calculs dérivés et les contrôles indépendants. Pour **389a1 seulement**, l’[audit existant](../Getting%20started/audit_389a1.md), §§1–2, rapporte aussi un calcul indépendant de A par Mellin et de R par duplication et hauteur de degré deux, sans recours à BSD pour R. Cet audit a été lu lors de la mise à jour ; son code n’a pas été réexécuté. Aucun recalcul indépendant des régulateurs des cinq autres courbes n’est ajouté. Tous ces contrôles numériques demeurent non certifiés par intervalles. Les données ne prouvent ici ni la finitude de Sha ni son ordre algébrique exact.

**Conclusion pour le §3 :** la comparaison confirme numériquement que le transport des hauteurs est uniforme en d, tandis que les nombres 40 et 1600 reflètent le degré de 389a1. La question globale restante demeure l’identification du terme dominant avec les invariants arithmétiques normalisés, non l’établissement de la règle d².

## Sources et reproductibilité

- [allgens.00000-09999](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allgens/allgens.00000-09999) : modèles, rang, structure de torsion et générateurs ; 3 137 696 octets.
- [allbsd.00000-09999](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allbsd/allbsd.00000-09999) : torsion, produit de Tamagawa, période, terme dominant, régulateur et Sha analytique ; 6 307 455 octets.
- [alldegphi.00000-09999](https://raw.githubusercontent.com/JohnCremona/ecdata/master/alldegphi/alldegphi.00000-09999) : degrés modulaires ; 2 216 137 octets.
- [Description officielle des champs](https://raw.githubusercontent.com/JohnCremona/ecdata/master/docs/file-format.txt). Licence : Artistic License 2.0.
- Révision `master` observée : `6fedd3ab463a70e52061ebc0b04832ad19fd2e01`. Les empreintes SHA-256 des trois téléchargements et les 18 lignes sources sont conservées dans le classeur, pour éviter toute dépendance à une modification ultérieure de `master`.

Le classeur comporte désormais six feuilles : **Comparaison** (entrées, formules et résidus décimaux liés), **Sources exactes** (lignes brutes), **Contrôle périodes** (calcul indépendant), **Conventions** (définitions et provenance), **Résidus décimaux** (instantanés multiprécision et contrôle de concordance) et **Statut des données** (portée et indépendance des contrôles). La mise à jour modifie le classeur et cette note en place ; les deux figures restent inchangées.
