# Stratégie du compte satisfying

## Point de départ (22/11/2026)
- Compte : @velero52 (nom affiché velero7171), publication via vidIQ.
- 23/11 : Nicolas trouve les premières versions pas assez satisfaisantes → tout refait : 3 jeux
  (cercle, barrières de verre, planche de Galton), sons apaisants sans musique (pas de morceaux d'artistes :
  droits d'auteur), 1 jeu de chaque par jour. Créneaux 12h15, 18h40, 21h20 (heure de Paris, ±10 min).
- Idées si les vues stagnent : boule qui grossit à chaque rebond, boules qui se dédoublent, course de billes.

## Bilans hebdomadaires

### Semaine du 23/11 (préparée le 23/11 vers 1h)
- 21 vidéos programmées via vidIQ (7 Galton, 7 barrières, 7 cercle), créneaux ~12h15 / 18h40 / 21h20.
- Retour de Nicolas : le son des barrières « casse les oreilles » → sons graves/médiums uniquement, filtre
  passe-bas 3,8 kHz, pas de scintillement aigu. Garder cette règle pour TOUS les jeux : rien de strident.
- Pas encore de stats : première analyse le 29/11.

### Analyse du 29/11/2026 (vidéos du 23 au 28/11, stats relevées le 29/11 vers 19h)
- Moyenne ≈ 180 vues/vidéo, très régulière (plateau ~150-240) : le compte reste dans la poussée de base
  de TikTok, aucune vidéo ne décolle. 0 commentaire et 0 partage malgré les légendes-questions ;
  likes ≈ 2,5 % des vues.
- Par jeu : barrières 194 vues moy., Galton 188, cercle 158.
- Cercle : 18-19 anneaux ≈ 200 vues (4 vidéos) ; 21-22 anneaux ≈ 80 vues (2 vidéos, les 2 pires du compte).
- Barrières : 18-19 barrières ≈ 205 vues ; 21 barrières = 136 (la plus faible des barrières).
- Galton : pas d'écart net selon le nombre de billes (522 → 178, 564 → 192, 607 → 194).
- Créneaux : 12h ≈ 192, 18h40 ≈ 161, 21h20 ≈ 188 (échantillon trop petit, on garde les 3 créneaux).
- Décision semaine du 30/11 : cercle forcé à 17-19 anneaux, barrières forcées à 18-19 ; légendes
  réécrites (plus de doublons dans la semaine), même règle 1 jeu de chaque par jour.
- À proposer à Nicolas si ça stagne encore : tester un 4e jeu (boule qui grossit, boules qui se dédoublent,
  course de billes) à la place d'un créneau, ou des vidéos plus courtes (~15 s) pour le taux de visionnage complet.

### Semaine du 30/11 au 06/12 (préparée le 29/11 au soir) — nouvelle formule
- Une 1re série de 21 vidéos dans l'ancien format (22-28 s, 1 jeu de chaque par jour) a été préparée, puis
  abandonnée : Nicolas a jugé la semaine passée « un gros flop » et a choisi de changer la formule.
- Nouvelle formule testée cette semaine (accord de Nicolas le 29/11) :
  - vidéos courtes ~12-14 s (`make_video.py --short`) pour viser un meilleur taux de visionnage complet ;
  - accroche en gros texte pendant les ~1,5 premières secondes (sert aussi de couverture) ;
  - nouveau jeu `grow_bounce` : la boule grossit à chaque rebond jusqu'à remplir le cercle (1 par jour) ;
  - les 2 autres créneaux du jour tournent entre barrières (5), Galton (5) et cercle (4, le plus faible).
- Mêmes 21 brouillons vidIQ réutilisés (vidéo et légende remplacées), mêmes créneaux ~12h15 / 18h40 / 21h20.
- Crédits vidIQ : 44 → 34 (analyse 2 × 5).
- À vérifier le 06/12 : vues de `grow_bounce` contre les anciens jeux, et vues des vidéos courtes contre ~180.

### Analyse du 06/12/2026 (stats relevées le 06/12 vers 19h) — semaine du 07 au 13/12
- **Semaine du 30/11 : rien n'a été publié.** Les 21 brouillons de la nouvelle formule sont restés en brouillon
  dans vidIQ (l'OK n'est jamais arrivé dans la session). Aucune donnée sur le format court ni sur `grow_bounce`.
  Dernière vidéo en ligne : 29/11 à 21h22.
- Les 22 vidéos publiées du 22 au 29/11 : moyenne 187 vues (plateau 140-250 ; les 2 cercles à 21-22 anneaux
  restent à ~80), 91 likes pour 4 109 vues (2,2 %), toujours 0 commentaire et 0 partage.
- Par jeu : barrières 197 vues moy., Galton 189, cercle 176. Créneaux : 12h ≈ 193, 18h40 ≈ 167, 21h20 ≈ 190.
- La vidéo test du 21/11 (cercle, hors posted.csv) reste la meilleure du compte : 706 vues.
- Décision : on teste enfin la formule validée le 29/11 — vidéos courtes 12-17 s avec accroche, `grow_bounce`
  1 fois par jour (à chaque créneau à tour de rôle), barrières 5, Galton 5, cercle 4 ; légendes de la semaine
  passée réutilisées (jamais publiées). 21 nouveaux brouillons vidIQ ; les 21 anciens restent en brouillon, inutilisés.
- Crédits vidIQ : 34 → 29 (un seul appel `vidiq_tiktok_my_post_analytics`, limit 50 : toutes les vidéos pour 5 crédits).
- Statut : brouillons prêts, en attente de l'OK de Nicolas.
- À vérifier le 13/12 : vues des vidéos courtes contre ~187, et `grow_bounce` contre les autres jeux.

### Analyse du 13/12/2026 (stats relevées le 13/12 vers 19h) — semaine du 14 au 20/12
- **Semaine du 07/12 : rien publié non plus** (2e semaine de suite). Les 21 brouillons sont restés en brouillon
  dans vidIQ, l'OK n'est pas arrivé. Dernière vidéo en ligne : 29/11 à 21h22 → compte silencieux depuis 2 semaines.
  42 anciens brouillons (semaines du 30/11 et du 07/12) restent inutilisés dans vidIQ, dates passées.
- Stats quasi identiques au 06/12 (aucune nouvelle vidéo) : 22 vidéos, 4 113 vues (moy. 187), 92 likes (2,2 %),
  0 commentaire, 1er partage (cercle du 28/11 18h37). Par jeu : barrières 197, Galton 189, cercle 176.
  Créneaux : 12h ≈ 194, 18h40 ≈ 167, 21h20 ≈ 190. Vidéo test du 21/11 toujours la meilleure : 706 vues.
- Décision : la formule courte n'a toujours pas été testée → on la garde telle quelle. 21 nouvelles vidéos
  12-17 s avec accroche, `grow_bounce` 1 fois par jour (créneau qui tourne), barrières 5, Galton 5, cercle 4
  (10-12 anneaux). Accroches variées (`ATTENDS LA FIN…` seulement 5/21 : `make_video.py` la tirait 12 fois sur 21,
  8 vidéos refaites avec `--hook`). Légendes neuves, plusieurs questions pour tenter d'obtenir des commentaires.
- Crédits vidIQ : 150 (recharge, prochaine le 11/01) → 145 (un appel `vidiq_tiktok_my_post_analytics`).
- Statut : 21 brouillons prêts, en attente de l'OK de Nicolas.
- À vérifier le 20/12 (si publié) : vues des vidéos courtes contre ~187, `grow_bounce` contre les autres jeux,
  et si les légendes-questions déclenchent enfin des commentaires.
