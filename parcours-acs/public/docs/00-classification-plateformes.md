# 00 — Classification des plateformes : niveaux de criticité et profils

> Un standard unique, des exigences proportionnées. Ce document fixe **à quel niveau d'exigence** chaque plateforme est soumise et **quels contrôles s'appliquent à son type**. Il se lit avant tous les autres : une règle du corpus ne s'applique qu'au niveau et au profil qu'elle vise. Il est la référence d'applicabilité de `MATRICE-ADOPTION.md` et de `16-cartographie-controles-internationaux.md`.

## 1. Principe

- Toute plateforme est **classée à J0** selon deux axes : un **niveau de criticité** (C1, C2 ou C3, §2) et un ou plusieurs **profils de plateforme** (§4).
- Une règle du corpus sans marquage de niveau s'applique **à tous les niveaux**. Une règle marquée **[C2+]** s'applique aux niveaux C2 et C3 ; une règle marquée **[C3]** ne s'applique qu'au niveau C3. Le marquage se combine avec le niveau d'exigence : `[MUST · C2+]`, `[SHOULD · C1]`.
- Une règle non applicable au niveau ou au profil du projet porte le statut `non applicable (niveau)` ou `non applicable (profil)` dans la matrice d'adoption. **Ce n'est pas une dérogation** et elle n'exige aucune ADR.
- Le niveau protège dans les deux sens : il interdit de soumettre un outil interne à la charge d'un système souverain, et il interdit de livrer un système souverain avec les exigences d'un outil interne.
- **Terminologie** : pour une plateforme C1, qui n'a pas de pré-production (§5.2), toute mention de la « pré-production » dans le corpus désigne l'environnement éphémère créé par la CI ou la préview de la PR (`07-cicd-supply-chain.md` §3). Les données réelles n'y sont jamais copiées.

## 2. Les trois niveaux de criticité

| Niveau | Définition | Exemples types |
|---|---|---|
| **C1 — Outil interne ou site à faible risque** | Utilisé par les collaborateurs authentifiés d'ACS Groupe ou de l'une de ses entités, ou site public consulté sans compte utilisateur ; au plus des données personnelles ordinaires et limitées (§3) ; indisponibilité contournable pendant plusieurs jours ; aucun engagement de service contractuel. | Rapports hebdomadaires, gestion de parc, pointage nominatif des collaborateurs, site vitrine avec formulaire de contact, outil de suivi interne |
| **C2 — Plateforme client ou publique** | Livrée à un client, ou ouverte à des utilisateurs externes disposant d'un compte ; traite des données personnelles au-delà du périmètre ordinaire et limité, ou des données métier d'un tiers ; indisponibilité qui interrompt l'activité d'un client ; engagement de service (SLA) contractuel. | Portail partenaire, plateforme métier d'un client, application mobile grand public, place de marché |
| **C3 — Système critique ou souverain** | Service public, système régalien ou ministériel, système financier, ou toute plateforme traitant des données sensibles (§3), quel que soit leur volume ; indisponibilité ou fuite à conséquence légale, réglementaire ou nationale ; obligations de continuité renforcées. | ERP ministériel, guichet unique de l'administration, plateforme de paiement, registre national |

## 3. Grille de classement

Chaque critère est évalué indépendamment. **Le niveau retenu est le plus élevé atteint par un seul critère** (règle du maximum) : une plateforme interne qui traite des données de santé est C3, quel que soit son nombre d'utilisateurs ou le volume des données.

Définitions applicables à la grille :

- **Données personnelles ordinaires et limitées** : identité professionnelle, coordonnées professionnelles, présence, affectation, véhicule de service, ou coordonnées saisies volontairement dans un formulaire de contact. Elles sont admises en C1 avec les contrôles de `15-gouvernance-des-donnees.md` (classification dans le schéma, finalité, rétention appliquée en code, accès restreint, droits des personnes).
- **Données sensibles** : santé, biométrie, données génétiques, numéros d'identification nationaux, données bancaires ou financières détaillées, données relatives aux infractions, opinions ou appartenances que la loi protège spécialement. **Toute donnée sensible classe la plateforme en C3**, quel que soit son volume.
- **Site public à faible risque** : consultation sans compte utilisateur, sans paiement, sans espace personnel ; le seul traitement de données admis est un formulaire de contact. Il relève de C1 au critère Utilisateurs. Un espace client, un compte utilisateur ou un paiement en fait une plateforme C2 au minimum.

| Critère | C1 | C2 | C3 |
|---|---|---|---|
| **Données traitées** | Internes ; au plus des données personnelles ordinaires et limitées | Données personnelles au-delà de ce périmètre, ou données métier d'un tiers | Toute donnée sensible, quel que soit le volume ; données régaliennes ou de citoyens |
| **Utilisateurs** | Collaborateurs authentifiés (même via internet) ; ou public anonyme d'un site à faible risque | Clients, partenaires ou public disposant d'un compte | Usagers d'un service public ou population à l'échelle nationale |
| **Impact d'une indisponibilité** | Contournable plusieurs jours | Interruption de l'activité d'un client en quelques heures | Interruption d'un service public ou d'un flux financier ; conséquence légale |
| **Impact d'une fuite de données** | Gêne interne | Atteinte aux personnes ou au client, notification réglementaire | Atteinte grave aux personnes, à l'État ou à la sécurité nationale |
| **Engagement contractuel ou réglementaire** | Aucun | SLA contractuel | SLA renforcé, obligation légale de continuité, audit externe imposé |

Règles de classement :

- Le classement est **proposé par le responsable technique, approuvé par le sponsor** et consigné dans `/docs/classification.md` du projet (gabarit §8) au plus tard à **J0**.
- Le client ou le contrat peut **imposer un niveau supérieur** ; il ne peut jamais en imposer un inférieur à celui de la grille.
- Classer une plateforme **en dessous** de la grille exige une ADR approuvée par la direction technique — c'est une dérogation, pas un classement.
- Le classement est **revalidé à chaque porte** (`12-cycle-de-vie-projet.md`) et **obligatoirement réexaminé** dès qu'un événement modifie un critère : ouverture au public, nouvelle catégorie de données, nouveau client, nouvel engagement contractuel.
- **Nouvel usage qui élève le niveau** (fonctionnalité qui collecte une donnée sensible, ouverture à des comptes externes, paiement…) : la fonctionnalité reste **désactivée en production** (feature flag, `04-regles-architecture.md` §8) tant que les contrôles du nouveau niveau qui la protègent ne sont pas en place et prouvés — autorisation, audit, chiffrement, isolation, sauvegarde, supervision. Tout contrôle manquant à l'activation suit le régime des dérogations ADR (`17-registre-risques-derogations.md` §3 bis), jamais celui de l'écart léger. Le reste de la mise en conformité au nouveau niveau s'applique à la porte suivante, avec un plan daté.
- **Reclassement constaté lors d'une revalidation de porte** : le nouveau niveau s'applique **à la porte en cours**. La porte n'est franchie que si ses critères sont tenus au nouveau niveau, ou si chaque écart fait l'objet d'une dérogation ADR approuvée (`17-registre-risques-derogations.md` §3 bis). Une plateforme n'entre jamais en production (J(n+2)) au niveau inférieur à celui constaté.

## 4. Profils de plateforme

Le profil décrit **la nature technique** de la plateforme ; il active ou retire des contrôles indépendamment du niveau. Une plateforme peut cumuler plusieurs profils (une application web avec son application mobile relève de P-WEB et P-MOB) : elle applique alors l'union des contrôles activés.

| Profil | Description | Contrôles retirés (non applicables) | Contrôles activés ou renforcés |
|---|---|---|---|
| **P-WEB** — Application web métier | Application serveur avec interface, base de données et logique métier (monolithe modulaire ou services) | Aucun | Corpus complet selon le niveau |
| **P-API** — API ou service backend | Service exposé à d'autres systèmes, sans interface utilisateur propre | Accessibilité de l'interface (02 §11) ; tests E2E d'interface | Contract-first, BOLA/BFLA, limitation de débit, idempotence (11) renforcés ; tests de contrat obligatoires |
| **P-FRONT** — Client riche (SPA) | Interface servie statiquement, consommant des API | Couches serveur, migrations, outbox, RLS (portés par l'API consommée) | CSP stricte, aucun secret embarqué, gestion des jetons côté client, budget de performance |
| **P-MOB** — Application mobile | Application iOS, Android ou multiplateforme | Couches serveur, migrations, outbox, RLS (portés par l'API consommée) | Aucun secret embarqué dans le binaire ; stockage local chiffré (trousseau du système) ; signature du binaire et chaîne de publication en magasin tracée ; épinglage de certificat [SHOULD · C2+] ; obfuscation [SHOULD · C3] |
| **P-SITE** — Site vitrine, CMS ou site statique | Site de contenu sans logique métier propre | Tests d'architecture en couches, SLO formalisés, catalogue SLI ; outbox si le site ne publie aucun événement asynchrone ; isolation multi-tenant et RLS si le site n'est pas multi-tenant et relève de C1 ou C2 (en C3, la défense en profondeur à trois niveaux s'applique) | En-têtes de sécurité, mises à jour du CMS et de ses extensions sous les délais de `06-securite-developpeur.md` §4, sauvegardes, formulaires protégés contre l'abus |
| **P-DATA** — Plateforme de données ou d'IA | Entrepôt, chaîne de traitement, modèle ou service d'IA | Tests E2E d'interface si aucune interface | Lignage et classification (15) renforcés ; contrôles IA et agents (19) ; qualité et fraîcheur des données en SLI |
| **P-SIG** — Plateforme cartographique | Système d'information géographique, tuiles, données géolocalisées | Aucun | Une donnée géolocalisée rattachée à une personne est une donnée personnelle (15) ; contrôle des volumes d'export ; cache de tuiles cloisonné selon les droits (04 §10) |

## 5. Matrice d'applicabilité par niveau

Cette matrice est la **source d'autorité** de l'applicabilité. Les documents du corpus portent le marquage correspondant ; en cas d'écart entre un document et cette matrice, la matrice prévaut et l'écart est corrigé par PR.

### 5.1 Invariants universels (tous niveaux, tous profils)

1. **Zero Trust** : tout accès à une ressource protégée est authentifié, autorisé et journalisé. Les accès anonymes sont explicitement déclarés et limités aux ressources publiques ; ils restent journalisés et soumis à limitation de débit.
2. **Journalisation** : aucune action d'écriture sans trace d'audit, en journal append-only.
3. **Chaîne d'approvisionnement maîtrisée** : lockfiles, audits bloquants, SBOM, quarantaine, signatures.
4. **Sauvegardes immuables** : règle 3-2-1 avec une copie hors de l'hôte de production et verrouillée en écriture ; restauration réellement testée.
5. **Secrets hors du code** : jamais en clair dans le code, les images ou les fichiers versionnés ; injectés à l'exécution. Un fichier chiffré versionné (SOPS + age) est admis : la clé de déchiffrement, elle, n'est jamais versionnée.
6. **Supervision hors production** : la production est observée depuis l'extérieur d'elle-même.

### 5.2 Exigences graduées

| Domaine | C1 — Outil interne | C2 — Client ou public | C3 — Critique ou souverain |
|---|---|---|---|
| **Environnements** (07 §3) | 2 : développement, production ; préview éphémère par PR [SHOULD] | 3 : développement, pré-production (données anonymisées), production | 4 : développement, pré-production, production, site de reprise |
| **Hébergement et orchestration** (07 §5) | Hôte unique (VPS ou VM), conteneurs orchestrés par Docker Compose, provisionnés par IaC (Ansible ou OpenTofu) | Pré-production isolée de la production (hôte ou compte distinct) ; conteneurs ; Kubernetes [MAY] | Architecture de référence : Kubernetes en haute disponibilité (07 §5) ; alternative admise par ADR démontrant les mêmes objectifs |
| **Exécution de la CI** (07 §1 bis) | Jobs de construction et de test hors de l'hôte de production (runner managé ou hôte dédié) ; mutualisation par ADR avec isolation démontrée | Hors de l'hôte de production | Hors de l'hôte de production |
| **Pipeline** (07 §1) | 8 étapes ; l'étape 7 s'exécute sur un environnement éphémère créé par la CI | 8 étapes, étape 7 sur la pré-production | 8 étapes, étape 7 sur la pré-production |
| **Déploiement en production** (07 §1) | Remplacement progressif des conteneurs + rollback en une commande, testé | Idem C1 ; fenêtre de déploiement annoncée au client si le contrat l'exige | Bleu/vert ou canary |
| **Intégrité du build** (07 §1 bis) | SLSA Build L2 | SLSA Build L2 | SLSA Build L2, L3 en cible |
| **Policy-as-code** (07 §1 bis) | Règles vérifiées dans le pipeline [MUST] | Pipeline + vérification au déploiement | Contrôleur d'admission (Kyverno, OPA Gatekeeper ou équivalent) |
| **Secrets** (07 §4) | Gestionnaire de secrets de la plateforme CI, ou fichiers chiffrés (SOPS + age) dont la clé de déchiffrement n'est jamais versionnée ; injectés à l'exécution | Coffre-fort (OpenBao) | Coffre-fort (OpenBao), rotation automatisée |
| **Outbox transactionnelle** (04 §3) | Obligatoire dès que la plateforme publie des événements asynchrones | Idem | Idem |
| **Audit** (04 §6) | Journal append-only de toute action d'écriture ; write-ahead sur l'administration [SHOULD] | Write-ahead sur le périmètre d'administration et les actions sensibles ; copie WORM | Write-ahead sur toute action métier ; refus 503 si journal indisponible sur l'administration ; copie WORM |
| **Défense en profondeur** (04 §7) | Bordure + application | Bordure + application ; base de données (RLS) [SHOULD] | Trois niveaux indépendants obligatoires |
| **Isolation au niveau base** (04 §14) | Obligatoire si multi-tenant | Obligatoire si multi-tenant | Obligatoire |
| **ASVS** (06 §1) | L1, complété par les exigences de protection des données de l'exception C1 (06 §1) | L2 | L2, L3 pour l'authentification, le paiement et les secrets |
| **MASVS** — profil P-MOB (06 §1) | MAS-L1 | MAS-L2 | MAS-L2 + MAS-R (résilience) |
| **Threat model** (06 §2) | Un threat model léger au cadrage | Par fonctionnalité majeure | Par fonctionnalité majeure, revu par la sécurité |
| **Test de charge** (05) | [SHOULD] avant production ; jalon bloquant pour tout module critique (05 §13) | Jalon bloquant avant production | Jalon bloquant avant chaque release majeure |
| **Supervision** (08 §1) | Sondes de disponibilité (Uptime Kuma) + suivi d'erreurs (Sentry), hors de l'hôte de production | C1 + traces et métriques OpenTelemetry (SigNoz) | C2 + SIEM (Wazuh) |
| **SLO et budget d'erreur** (08 §2, §10) | Disponibilité mesurée, sans budget formel | SLO contractuel + budget d'erreur | SLO + budget d'erreur à conséquences graduées |
| **Astreinte** (08 §7) | Aucune ; heures ouvrées | Si le SLA couvre les heures non ouvrées | Obligatoire, rotation d'au moins trois personnes |
| **Restauration de sauvegarde testée** (08 §4) — intervalle maximal entre deux restaurations réelles | 120 jours | 30 jours | 30 jours |
| **RPO / RTO de référence** (08 §4) | 24 h / 24 heures ouvrées | 24 h / 8 h (contractualisés) | 1 h / 4 h (contractualisés) |
| **Bascule sur site de reprise** (08 §4) | Non applicable | Non applicable | Semestrielle, chronométrée |
| **Exercices** (08 §12) | Restauration + reconstruction de l'hôte par l'IaC (annuelle) | C1 + game day annuel | Programme complet (08 §12) |
| **Auto-audit** (14) | Semestriel | Trimestriel | Trimestriel + audit externe annuel |

## 6. Coût d'exploitation et équipe minimale

Un niveau qu'on ne peut pas tenir ne protège personne : il produit des preuves fictives. Le classement s'accompagne donc d'une **vérification de capacité** consignée dans `/docs/classification.md`.

| Niveau | Équipe minimale pour tenir le niveau | Ordre de grandeur de l'infrastructure |
|---|---|---|
| **C1** | Un développeur référent + un responsable technique à temps partiel | Un hôte de production (plusieurs plateformes C1 peuvent le partager) + un stockage de sauvegarde externe + la supervision mutualisée |
| **C2** | L'équipe projet + un référent DevOps nommé ; astreinte si le SLA l'exige | Production et pré-production séparées + stockage de sauvegarde externe + supervision mutualisée |
| **C3** | Un DevOps/SRE dédié, un référent sécurité, une astreinte d'au moins trois personnes | Grappe de trois nœuds au minimum + site de reprise + SIEM + supervision dédiée |

- Si l'équipe minimale n'est pas disponible, **le niveau n'est pas abaissé** : le manque est inscrit comme risque au registre (`17-registre-risques-derogations.md`) avec un plan daté, et le sponsor décide en connaissance de cause du démarrage.
- Plusieurs plateformes C1 **peuvent partager un même hôte de production** si chacune dispose de ses conteneurs, de son réseau interne, de ses secrets et de sa base de données distincts. Une plateforme C2 ou C3 ne partage jamais son hôte de production avec une plateforme d'un niveau inférieur.
- Les **jobs de construction et de test** ne s'exécutent pas, par défaut, sur l'hôte de production, quel que soit le niveau (`07-cicd-supply-chain.md` §1 bis ; en C1 seulement, exception par ADR avec isolation démontrée) : l'ordre de grandeur C1 inclut donc un runner managé par la plateforme CI ou un petit hôte de CI distinct.

## 7. Contrôle associé

| ID | Exigence | Preuve attendue | Responsable | Fréquence |
|---|---|---|---|---|
| ACS-PRJ-001 | Plateforme classée (niveau et profils) à J0, revalidée à chaque porte | `/docs/classification.md` daté et approuvé | Responsable technique | À chaque porte |

## 8. Gabarit `/docs/classification.md`

```markdown
# Classification de la plateforme

- Plateforme : <nom>
- Date : <AAAA-MM-JJ> — Porte : <J0, J1…>
- Proposé par : <responsable technique> — Approuvé par : <sponsor>

## Évaluation (règle du maximum)

| Critère | Niveau | Justification (une phrase) |
|---|---|---|
| Données traitées | C? | |
| Utilisateurs | C? | |
| Impact d'une indisponibilité | C? | |
| Impact d'une fuite de données | C? | |
| Engagement contractuel ou réglementaire | C? | |

**Niveau retenu** : C? — **Niveau imposé par le contrat** (le cas échéant) : C?

## Profils

<P-WEB, P-API, P-FRONT, P-MOB, P-SITE, P-DATA, P-SIG — un ou plusieurs>

## Vérification de capacité (§6)

- Équipe minimale disponible : oui / non (si non : risque RSK-… au registre)
- Hébergement conforme au niveau : <description>

## Historique des reclassements

| Date | Ancien niveau | Nouveau niveau | Motif | Approbateur |
|---|---|---|---|---|
```

## 9. Cas de référence

Ces cas fixent l'interprétation de la grille. Un classement qui s'en écarte pour une situation comparable se justifie dans `/docs/classification.md`.

| Cas | Critère déterminant | Classement | Conséquences principales |
|---|---|---|---|
| **Application web interne** : suivi de parc automobile utilisé par les collaborateurs authentifiés ; noms des conducteurs et affectations des véhicules | Données personnelles ordinaires et limitées ; collaborateurs uniquement | **C1**, P-WEB | Hôte de production partageable avec d'autres C1 ; Docker Compose + Ansible ; CI hors de l'hôte de production ; environnement éphémère en CI ; sauvegardes immuables externes, restauration réelle au plus tous les 120 jours ; Uptime Kuma + Sentry ; ASVS L1 avec l'exception C1 (06 §1) |
| **Site vitrine** : pages de présentation et formulaire de contact, sans compte utilisateur | Site public à faible risque | **C1**, P-SITE | Pas d'outbox, de RLS ni de tests d'architecture en couches ; en-têtes de sécurité, mises à jour du CMS dans les délais, formulaire protégé contre l'abus, rétention des messages de contact |
| **API partenaire** : API consommée par les systèmes d'un client, données métier du client, SLA contractuel | Données métier d'un tiers ; engagement contractuel | **C2**, P-API | Pré-production isolée ; coffre-fort de secrets ; SigNoz ; SLO et budget d'erreur ; restauration réelle au plus tous les 30 jours ; ASVS L2 ; tests de contrat et protections BOLA/BFLA renforcés |
| **Système institutionnel** : guichet en ligne d'une administration, comptes d'usagers, pièces d'identité | Données de citoyens et données sensibles ; service public | **C3**, P-WEB + P-API | Architecture Kubernetes HA de référence ; site de reprise ; défense en profondeur à trois niveaux ; audit write-ahead avec refus 503 ; SIEM ; astreinte ; ASVS L2 et L3 sur l'authentification ; audit externe annuel |
