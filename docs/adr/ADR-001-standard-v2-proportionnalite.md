# ADR-001 — Exigences du standard proportionnées au niveau de criticité et au profil (v2.0)

- **Contexte** : la v1.x imposait à toute plateforme les exigences d'un système critique (quatre environnements dont un site de reprise, Kubernetes trois nœuds, coffre-fort de secrets, write-ahead généralisé). Les outils internes ne pouvaient pas être conformes sans dérogations répétées, ce que `17-registre-risques-derogations.md` §4 désigne comme un sujet de refonte du corpus.
- **Décision** : classer chaque plateforme à J0 par niveau (C1, C2, C3) et par profil (`00-classification-plateformes.md`) ; les exigences ci-dessous cessent d'être applicables aux niveaux inférieurs et y sont remplacées par les mesures indiquées :
  - pré-production [C1] → environnement éphémère créé par la CI (`07` §3) ;
  - site de reprise [C1, C2] → sauvegardes immuables externes et reconstruction de l'hôte par l'IaC, exercée annuellement (`07` §3, `08` §4) ;
  - Kubernetes [C1, C2] → Docker Compose provisionné par IaC, avec les règles communes de `07` §5 ;
  - coffre-fort de secrets [C1] → secrets de la plateforme CI ou fichiers chiffrés SOPS dont la clé n'est jamais versionnée (`07` §4) ;
  - write-ahead et WORM [C1], refus 503 [C1, C2] → journal append-only de toute écriture (`04` §6) ;
  - niveau base de la défense en profondeur [C1, C2 hors multi-tenant] → bordure + application (`04` §7) ;
  - bleu/vert ou canary [C1, C2] → remplacement progressif + rollback testé (`07` §1) ;
  - outbox → obligatoire dès qu'un événement asynchrone existe (`04` §3) ;
  - SLO formels, astreinte, SIEM [C1] → mesure de disponibilité, heures ouvrées avec RTO de 24 heures ouvrées, Uptime Kuma + Sentry (`08`) ;
  - restauration mensuelle [C1] → intervalle maximal de 120 jours entre deux restaurations réelles (choix assumé, un peu plus long qu'un trimestre), compensée par l'immuabilité des sauvegardes, leur copie hors de l'hôte et l'exercice annuel de reconstruction (`08` §4) ;
  - auto-audit trimestriel [C1] → semestriel, compensé par les contrôles de conformité automatisés en CI (`18` §4) (`14`) ;
  - jalon de charge bloquant [C1] → recommandé, sauf module critique (`05` §13) ;
  - threat model par fonctionnalité [C1] → threat model de la plateforme au cadrage, relu à chaque nouveau flux (`06` §2).
  Les invariants (`README.md`) restent universels ; les exigences du niveau C3 sont inchangées.
- **Alternatives écartées** : maintenir le corpus unique et traiter les écarts par dérogation (dérogations permanentes, perte d'autorité du standard) ; créer un standard allégé distinct (deux corpus divergents, double maintenance).
- **Risques acceptés** : pour les plateformes C1, une indisponibilité hors heures ouvrées peut durer jusqu'à la reprise ; une perte de données peut atteindre 24 heures ; une sauvegarde qui s'exécute mais produit une copie inutilisable peut rester inaperçue jusqu'au test de restauration suivant, soit au plus 120 jours ; l'échec d'une sauvegarde planifiée, lui, déclenche une alerte immédiate à tous les niveaux (`08` §4), contrôle compensatoire de cette cadence. Ces risques sont proportionnés à la définition du niveau C1 (indisponibilité contournable plusieurs jours, pas de donnée sensible, pas d'engagement contractuel) ; tout dépassement de ces conditions reclasse la plateforme (`00` §3).
- **Conséquences** : chaque projet produit `/docs/classification.md` (`ACS-PRJ-001`) et migre sa matrice à la prochaine porte (`GUIDE-MIGRATION-V2.md`) ; le classement sous la grille exige une ADR de la direction technique ; les jobs de construction et de test quittent l'hôte de production (`07` §1 bis), ce qui ajoute un runner managé ou un hôte de CI au coût d'infrastructure C1.
- **Statut / date / approbateur** : proposée / 12 décembre 2026 / [responsable technique — approbation à la revue de la PR]
