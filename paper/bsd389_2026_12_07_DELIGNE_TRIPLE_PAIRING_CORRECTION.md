# BSD 389a1 — 2026-12-07 : correction du support global d’ordre trois

## Conclusion du test de la biextension

La biextension de Poincaré rigidifiée sur E x E^vee, tirée en arrière par la paramétrisation modulaire, porte la hauteur de Néron–Tate bilinéaire. Elle ne constitue pas, à elle seule, une construction d’intersection d’ordre trois. Le fait que det(H) soit un polynôme cubique en une forme bilinéaire ne produit pas les intersections locales de troisième ordre du noyau de Monroe.

Il faut donc distinguer :
1. la biextension, qui fournit la hauteur bilinéaire et sa décomposition locale ;
2. un accouplement arithmétique triple sur le modèle régulier de Y = X_0(389) x X_0(389), de dimension relative 2 sur Spec(Z), qui peut être formalisé par un accouplement de Deligne de trois fibrés en droites métrisés (ou son raffinement dérivé/f-isotypique).

## Cible unique : comparaison arithmétique triple

La construction recherchée doit produire des données f-isotypiques intégrales et métrisées L_1,L_2,L_3 sur un modèle régulier propre et plat de Y, ou une version dérivée équivalente, canoniquement attachées au réseau M = E(K)/tors de rang 3 et aux configurations de Heegner. Leur accouplement triple doit satisfaire une identité de comparaison avec la ligne déterminant de la hauteur :

- ses composantes finies aux places auxiliaires doivent reproduire les intersections Gross–Ribet, avec les normalisations inert/ramifiée déjà fixées ;
- sa composante archimédienne doit produire le terme de Green g_2(u_gamma) dans la normalisation commune ;
- sa valeur globale, après projection f x f et régularisation prescrite par Monroe, doit être exactement det(H_K^BSD), et non seulement un multiple rationnel ou une expression ayant la même forme.

L'identité de polarisation mixte
  det(H_K^BSD) = somme_{v1,v2,v3} MD(H_v1,H_v2,H_v3)
reste une identité algébrique exacte, mais ne construit pas les classes L_i ni leur identification avec le noyau de Monroe.

## Statut logique

L’accouplement de Deligne fournit un formalisme disponible pour les intersections triples sur Y ; il ne prouve pas l’existence des fibrés/classes f-isotypiques requis, leur intégralité, ni les égalités locales et archimédiennes ci-dessus. Ces identifications constituent une seule conjecture de comparaison globale (la forme précise de la question 17.5 de Monroe), et non une série de nouveaux problèmes indépendants.

Aucune conclusion BSD finale n’est revendiquée à ce stade. Le verrou n’est pas un calcul local supplémentaire : c’est la construction canonique de ces données globales et la preuve de leur compatibilité avec la ligne déterminant de Selmer et la hauteur de Néron–Tate.
