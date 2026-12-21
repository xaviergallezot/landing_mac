# Livraison — Rentrée décalée 2026/2027 (brief de Rami Ghorra, 21/12/2026)

## 1. Fichiers modifiés / créés (sources ; `newsite/dist/` est régénéré par `build.py`)

| Fichier | Changement |
|---|---|
| `.claude/agents/com-reviewer.md`, `design-reviewer.md`, `webdesign-reviewer.md`, `alt-auditor.md` | **Créés** : 4 agents de revue en lecture seule |
| `newsite/pages/justplaycasting.html` | **Créé** : page `/justplaycasting` |
| `newsite/tools/image_sizes.py`, `image_sizes.json` | **Créés** : dimensions des images (width/height) |
| `newsite/pages/index.html` | 3 boutons du hero, bandeau JustPlayCasting, Portes Ouvertes en mars |
| `newsite/pages/inscription.html` | Bloc « Rentrée décalée », lien JustPlayCasting, Portes Ouvertes en mars |
| `newsite/pages/stages.html` | Stage intensif de rattrapage, 230 €, ouvert à tous, kicker et texte des intensifs |
| `newsite/pages/jpo.html` | 20 & 21 mars 2027, planning sans horaires, formulaire par jour |
| `newsite/pages/planning.html`, `tarifs.html`, `cours-essai.html` | Noms, prix et dates harmonisés |
| `newsite/pages/acting.html`, `scenario-real.html`, `tarifs.html` | Textes alternatifs |
| `newsite/pages/contact.html`, `newsite/partials/footer.html` | Hiérarchie des titres |
| `newsite/partials/header.html`, `footer.html` | Onglet et lien JustPlayCasting |
| `newsite/assets/style.css` | Bloc rentrée, page JustPlayCasting, bouton collant, menu (bascule à 1000 px, version compacte, défilement mobile), `--red-text` (contraste des étiquettes) |
| `newsite/assets/site.js` | Créneaux JPO de mars, `?stage=rattrapage`, suivi `cta_click`, bouton collant |
| `newsite/build.py` | Page JustPlayCasting (titre, description, sitemap, FAQPage, BreadcrumbList), Events JSON-LD, métadonnées JPO, width/height + lazy + alt des landings |
| `newsite/static/jpo/index.html` | Landing : JPO de mars sans horaires |
| `newsite/tools/build_landing_stages.py` | Landing `/stages/` : stage d'hiver à la une, stage de rattrapage, 230 € |
| `newsite/static/llms.txt`, `docs/FACTS_REGISTER.md`, `docs/CHANGELOG.md`, `newsite/README.md` | Faits et documentation |

## 2. Tableau des textes alternatifs (avant → après)

Toutes les images ont désormais un alt (< 125 caractères), des attributs width/height et `loading="lazy"` hors premier écran.
Les copies `aria-hidden` des carrousels gardent `alt=""` (décoratives).
Sur les landings, l'alt est calculé d'après la photo réellement affichée.

| Page | Image | Alt avant | Alt après |
|---|---|---|---|
| acting.html | `methode-declencher.jpg` | Acteur en scène, émotion | Acteur au regard intense dans la pénombre : une émotion déclenchée en scène |
| acting.html | `actrice-emotion-forte-method-acting-center.jpg` | Déclencher | Actrice penchée sur un canapé, le visage ouvert par une émotion forte : déclencher |
| acting.html | `scene-a-deux-tournage-interieur-method-acting-ce` | Maîtriser | Scène à deux tournée en intérieur, jeu retenu près d’une lampe : maîtriser |
| acting.html | `hero-jeu-face-camera.jpg` | Reproduire | Acteur filmé en gros plan sur l’écran d’une caméra : reproduire l’émotion à chaque prise |
| scenario-real.html | `hero-tournage-exterieur.jpg` | Équipe au combo pendant un tournage | Tournage en extérieur : clap devant une actrice aux cheveux longs, dans un jardin |
| scenario-real.html | `22Lines22-de-Riccardo-Monica-min.png` | « Lines » de Riccardo Monica | Affiche du film « Lines » de Riccardo Monica |
| scenario-real.html | `22Goodbye-Melodie22-de-Davids-Barrouk-min.png` | « Goodbye Mélodie » de Davids Barrouk | Affiche du film « Goodbye Mélodie » de David Barrouk |
| scenario-real.html | `Cheap-Thrill_-de-Davids-Barrouk-Obedience-Films-` | « Cheap Thrill » de Davids Barrouk | Affiche du film « Cheap Thrill » de David Barrouk |
| scenario-real.html | `affichenoirjuifetborgne_sammydavisjr_1760365016.` | « Noir, juif et borgne » | Affiche « Noir juif et borgne », odyssée musicale de Hugues Duquesne et Larry Benzaken |
| scenario-real.html | `MV5BMWEwZDY1MTUtNWY2MC00NzY0LTk3MjEtMzJhOGI0NGIw` | Film réalisé par un ancien du programme | Affiche du film « Mitraille & Mascara » de Rami Ghorra |
| scenario-real.html | `MV5BODFhOTMwZDYtMzU5My00YWI0LTg3NTAtNDIzZDRiYTEy` | Film réalisé par un ancien du programme | Affiche du film « How to be Kong » de Riccardo Monica |
| scenario-real.html | `MV5BODgxZGFmNzUtZmFjZC00YjFhLWJhYzktNDg3NjA3NDE4` | Film réalisé par un ancien du programme | Affiche du film « Miroir » |
| scenario-real.html | `MV5BYmY2MTExZGMtMGJlMi00NzhhLTg5YzItYWFiNzE0Mjdi` | Film réalisé par un ancien du programme | Affiche du film « La Guerre des autres » de Rami Ghorra |
| scenario-real.html | `MV5BYzAxMDY5ZjUtNzc4Mi00NzAzLTk4NjgtMzUzNTYyNTNl` | Film réalisé par un ancien du programme | Affiche du film « Sève » |
| scenario-real.html | `8227-NtHH2rIV3cEI0SGht47D-catalogue.jpg` | Film réalisé par un ancien du programme | Affiche « Larry Benzaken, journal d’une banalité extraordinaire » |
| scenario-real.html | `95495ae71c-poster.jpg` | Film réalisé par un ancien du programme | Affiche du film « La Onzième Plaie » |
| tarifs.html | `portrait-acteur-method-acting-center.jpg` | Portrait d'acteur | Élève acteur souriant, la main au menton, en atelier au Method Acting Center |
| jpo/index.html | `methode-declencher.jpg` | Acteur en scène, émotion brute | Acteur au regard intense dans la pénombre : une émotion déclenchée en scène |
| jpo/index.html | `methode-maitriser.jpg` | Acteur en scène, émotion maîtrisée | Acteur au visage grave et maîtrisé, éclairé dans l’obscurité |
| jpo/index.html | `etreinte-emotion-scene-a-deux-method-acting-cent` | Une actrice enlace un acteur en pleurs pendant une scène | Une actrice enlace un acteur en pleurs pendant une scène à deux |
| jpo/index.html | `jpo-atelier-scene.jpg` | Atelier de travail de scène en conditions réelles | Face-à-face entre deux acteurs assis à une table en bois pendant un atelier |
| jpo/index.html | `jpo-atelier-echange.jpg` | Échange avec les coachs pendant un atelier | Acteurs et équipe réunis autour d’un moniteur pendant un tournage, dans une grange |
| jpo/index.html | `jpo-atelier-diner.jpg` | Scène jouée pendant un atelier immersif | Scène de dîner jouée en atelier : trois acteurs autour d’une table, lumière rouge et verte |
| jpo/index.html | `travail-de-scene-noir-et-blanc-method-acting-cen` | Deux acteurs en travail de scène, noir et blanc | Scène à deux en noir et blanc : un acteur et une actrice se font face |
| stages/index.html | `methode-declencher.jpg` | Acteur en scène, émotion brute | Acteur au regard intense dans la pénombre : une émotion déclenchée en scène |
| stages/index.html | `methode-maitriser.jpg` | Acteur en scène, émotion maîtrisée | Acteur au visage grave et maîtrisé, éclairé dans l’obscurité |
| stages/index.html | `etreinte-emotion-scene-a-deux-method-acting-cent` | Actrice en jeu, émotion juste | Une actrice enlace un acteur en pleurs pendant une scène à deux |
| stages/index.html | `travail-de-scene-noir-et-blanc-method-acting-cen` | Deux acteurs en travail de scène, noir et blanc | Scène à deux en noir et blanc : un acteur et une actrice se font face |
| jposr/index.html | `tournage-acting-camera-stage-method-acting-cente` | Cours d’essai gratuit | Caméra sur trépied filmant un acteur assis pendant un stage Acting Caméra |
| jposr/index.html | `retour-camera-tournage-exterieur-actrices-method` | Stages week-end et intensifs | Retour caméra en tournage extérieur : un cadreur filme deux actrices |
| jposr/index.html | `direction-acteurs-stage-scenario-realisation-met` | Inscription à la formation | Un réalisateur dirige deux actrices assises pendant un stage de scénario et réalisation |
| jposr/index.html | `scene-a-deux-tournage-interieur-method-acting-ce` | Journées Portes Ouvertes | Scène à deux tournée en intérieur : une actrice et un acteur près d’une lampe |
| jposr/index.html | `tournage-equipe-terrasse-acteurs-method-acting-c` | Scène jouée pendant un atelier immersif | Tournage en terrasse : deux acteurs à table entourés de l’équipe technique |
| jposr/index.html | `22Lines22-de-Riccardo-Monica-min.png` | « Lines » de Riccardo Monica | Affiche du film « Lines » de Riccardo Monica |
| jposr/index.html | `22Goodbye-Melodie22-de-Davids-Barrouk-min.png` | « Goodbye Mélodie » de Davids Barrouk | Affiche du film « Goodbye Mélodie » de David Barrouk |
| jposr/index.html | `Cheap-Thrill_-de-Davids-Barrouk-Obedience-Films-` | « Cheap Thrill » de Davids Barrouk | Affiche du film « Cheap Thrill » de David Barrouk |
| jposr/index.html | `affichenoirjuifetborgne_sammydavisjr_1760365016.` | « Noir, juif et borgne » | Affiche « Noir juif et borgne », odyssée musicale de Hugues Duquesne et Larry Benzaken |
| jposr/index.html | `MV5BMWEwZDY1MTUtNWY2MC00NzY0LTk3MjEtMzJhOGI0NGIw` | Film réalisé par un ancien du programme | Affiche du film « Mitraille & Mascara » de Rami Ghorra |
| jposr/index.html | `MV5BODFhOTMwZDYtMzU5My00YWI0LTg3NTAtNDIzZDRiYTEy` | Film réalisé par un ancien du programme | Affiche du film « How to be Kong » de Riccardo Monica |
| jposr/index.html | `MV5BODgxZGFmNzUtZmFjZC00YjFhLWJhYzktNDg3NjA3NDE4` | Film réalisé par un ancien du programme | Affiche du film « Miroir » |
| jposr/index.html | `MV5BYmY2MTExZGMtMGJlMi00NzhhLTg5YzItYWFiNzE0Mjdi` | Film réalisé par un ancien du programme | Affiche du film « La Guerre des autres » de Rami Ghorra |
| jposr/index.html | `MV5BYzAxMDY5ZjUtNzc4Mi00NzAzLTk4NjgtMzUzNTYyNTNl` | Film réalisé par un ancien du programme | Affiche du film « Sève » |
| jposr/index.html | `8227-NtHH2rIV3cEI0SGht47D-catalogue.jpg` | Film réalisé par un ancien du programme | Affiche « Larry Benzaken, journal d’une banalité extraordinaire » |
| jposr/index.html | `95495ae71c-poster.jpg` | Film réalisé par un ancien du programme | Affiche du film « La Onzième Plaie » |
| jposr/index.html | `travail-de-scene-noir-et-blanc-method-acting-cen` | Deux acteurs en travail de scène, noir et blanc | Scène à deux en noir et blanc : un acteur et une actrice se font face |
| justplaycasting.html | `hero-jeu-face-camera.jpg` | (nouvelle page) | Acteur filmé en gros plan sur l'écran d'une caméra : se former au MAC, passer des castings avec JustPlayCasting |

## 3. Images à texte incrusté restantes

- **Affiches de films** (carrousels, 19 fichiers) : le texte incrusté (titre, crédits) est inhérent à l'affiche.
  - Les affiches ne changent pas (consigne du propriétaire).
  - Leur alt reprend le titre et le nom lisibles sur l'affiche.
  - Rien à refaire.
- **Aucune bannière ni visuel du MAC** ne porte de titre, de date, de prix ou de CTA incrusté. Ce sont des photos, et tout le texte est en HTML.

## 4. Rapport de revue fusionné (com, design, webdesign ; 2 tours)

### Bloquants corrigés

| # | Constat | Correction | Agent |
|---|---|---|---|
| 1 | Débordement horizontal de 961 à 1 160 px avec le nouvel onglet | Bascule du burger à 1 000 px + menu compact de 1 000 à 1 240 px ; vérifié de 375 à 1 440 px | webdesign |
| 2 | Menu mobile : « S'inscrire » inaccessible sur les petits écrans | Panneau défilant (`max-height`, `overflow-y`) ; burger 44 × 44 px | webdesign |
| 3 | Page JustPlayCasting : mode d'envoi de l'accès inventé (« l'équipe vous transmet », « pas de code promo ») | Formulation neutre : « vous recevez votre accès avec le mois offert », page + JSON-LD | com |
| 4 | Planning : ligne JPO de décembre passée avec un bouton « Réserver » | Ligne retirée ; la frise masque déjà le bouton des dates passées | com |
| 5 | Contraste des étiquettes (`.tag`, `.pill`) à environ 4,1:1 | Token `--red-text` #C41E18, à 4,8–5,3:1 (AA) | design |

### Mineurs corrigés
- Kicker et texte « Pendant les vacances » sur les stages de janvier.
- Description de la page Inscription ramenée à 151 caractères.

### Remontés mais non retenus (justifiés)
- **Stages passés en `EventScheduled` dans le JSON-LD** : faux positif. `build.py` retire déjà les événements dont la date est passée.
- **Réservation JPO par jour, sans horaire** : choix validé par le propriétaire (point B du plan).
- **Ordre des étapes Acting** (ateliers dès la 1re semaine avant le stage du 9) : c'est l'ordre du brief.

## 5. Améliorations proposées, en attente de validation

| # | Proposition | Source | Effort |
|---|---|---|---|
| 1 | Alignement « 1 mot-clé par page » (title, H1, 1er paragraphe, H2, alt, meta) sur les pages existantes : cela demande de réécrire des H1 validés (ex. « Le talent, ça s'apprend. »), à faire page par page avec l'équipe. Fait pour JustPlayCasting. | brief §6 | M |
| 2 | Landing `/jpo/` : la section « formations » parle encore de la rentrée de janvier, dépassée lors des JPO de mars (point C du plan) | plan | S |
| 3 | Hero de l'accueil : un seul bouton plein (« Rentrée de janvier »), les deux autres en contour, plus une ligne d'explication de la rentrée de janvier | design, com | S |
| 4 | Bascule automatique après le 10/01 : landing `/stages/` et bouton du hero de `stages.html` vers le stage de rattrapage, puis Acting Caméra | com | M |
| 5 | Libellé Improvisation : « Gagner en spontanéité » (landing) / « Inventer dans l'instant » (site) → un seul nom | com | S |
| 6 | CTA « Demander mon inscription en janvier » qui pré-remplit le formulaire (rentrée = janvier, programme) | com | S |
| 7 | JustPlayCasting : H1 en taille « h-lg » et « 1 mois offert » en plein plutôt qu'en contour ; photo avec un visage plus grand | design | S |
| 8 | Planning : « rentrée décalée du 4 janvier pour toutes les formations » à préciser pour le Scénario | com | S |
| 9 | Accessibilité : lien « Aller au contenu », Échap pour fermer le menu, `fetchpriority` sur l'image du hero, zones tactiles du pied de page et de la barre d'annonce | webdesign | S |
| 10 | Mesure : installer une balise Google pour exploiter `cta_click` et ajouter `data-track` sur « S'inscrire » et « Rentrée de janvier » | webdesign | S |
| 11 | Tokens `--blue`, `--red-tint`, et un seul bleu pour le Scénario (#2e6da4 et #4a6fb5 coexistent) | design | S |
| 12 | Landings : hiérarchie h2 → h4 (cartes, pied de page), qui touche la typographie mobile des landings | audit | S |

## 6. Points bloqués faute d'information (TODO dans le code)

| Point | Où | Ce qui est affiché en attendant |
|---|---|---|
| ~~Date exacte du « 1er week-end de janvier » (Scénario)~~ | `inscription.html` | **Résolu le 21/12** : « Vous rejoignez le groupe en cours d'année » + « 4 sessions de rattrapage de 5 h » |
| Horaires des JPO de mars et dates des cours de la semaine | `jpo.html`, `site.js`, landing `/jpo/` | **Mis à jour le 21/12** : réservation sans jour ni horaire (« Week-end des 20 & 21 mars, jour et horaire à venir »), planning publié après la rentrée |
| ~~Mode d'envoi du lien de remise JustPlayCasting~~ | `justplaycasting.html` | **Résolu le 21/12** : « Une fois inscrit(e), l'école vous transmet de quoi créer votre compte, avec 1 mois offert » |
| Durée de l'échelonnement du paiement | `inscription.html` | « Paiement échelonné possible ». Probablement jusqu'en août : en attente de confirmation, non affiché |
| ~~Qui a droit au mois offert~~ | `justplaycasting.html` | **Résolu le 21/12** : inscription à une formation complète, activation au choix |
| Suivi des clics | `site.js` | Événement prêt dans le `dataLayer`, mais aucune balise de mesure installée |
