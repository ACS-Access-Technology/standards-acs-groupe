# 07 — CI/CD et chaîne d'approvisionnement

> **Applicabilité** : le pipeline et la chaîne d'approvisionnement (§1, §1 bis, §2, §6) s'appliquent à tous les niveaux. Les environnements, l'hébergement, le mode de déploiement et la gestion des secrets sont gradués par niveau (§3 à §5) selon `00-classification-plateformes.md` §5.

## 1. Pipeline CI/CD — étapes bloquantes, dans l'ordre

1. Lint + formatage
2. Tests unitaires et d'intégration (contre le SGBD réel du projet)
3. Tests d'architecture (contrat de couches/modules)
4. SAST + scan des dépendances + scan des images
5. Génération du SBOM (CycloneDX), conservé en artefact
6. Signature d'artefact/image (cosign ou équivalent)
7. Déploiement en pré-production + tests E2E — **[C1]** sur un environnement éphémère créé et détruit par la CI ; **[C2+]** sur la pré-production
8. (release) Déploiement en production — **[C1, C2]** remplacement progressif des conteneurs avec contrôle de santé ; **[C3]** bleu/vert ou canary

Règles :

- **Échec d'une étape = pipeline arrêté.** Pas de re-run pour « faire passer » sans correction ou justification écrite.
- La suite de tests de sécurité s'exécute **en arrêt au premier échec**.
- Actions/plugins CI **épinglés par empreinte SHA**, jamais par tag mobile.
- Le déploiement n'accepte que des **artefacts signés** ; la signature est vérifiée au déploiement.
- **Rollback : une commande, documentée, testée à chaque release majeure.** Si le rollback n'a pas été testé, la release n'est pas prête.

## 1 bis. Intégrité de la chaîne de build (objectif SLSA)

- **Niveau cible : SLSA Build L2 dès les fondations, à tous les niveaux** (build exécuté par la plateforme CI, jamais sur un poste de développeur ; provenance signée générée) ; **L3 en cible [C3]** (build isolé, provenance infalsifiable). Le niveau atteint est déclaré dans la matrice d'adoption.
- **Provenance et attestations** : chaque artefact de release porte une attestation de provenance (qui a construit quoi, depuis quel commit, avec quelles dépendances — SLSA provenance / in-toto) vérifiable au déploiement, en plus de la signature.
- **Builds isolés, runners éphémères** : un job de build ne réutilise jamais l'état d'un job précédent ; les runners sont jetables ; les secrets de build sont à portée minimale et jamais accessibles aux étapes de test de code non revu.
- **Séparation entre CI et production** (tous niveaux) :
  - Les jobs de **construction et de test** s'exécutent **hors de l'hôte de production** : runner managé par la plateforme CI, ou hôte de CI dédié. Un dépôt privé et un conteneur jetable ne suffisent pas à isoler un job de l'hôte qui l'exécute.
  - **[C1]** Exécuter ces jobs sur l'hôte de production exige une **ADR** démontrant l'isolation : machine virtuelle ou micro-VM par job (ou isolation noyau équivalente), aucun montage du socket Docker, des volumes ou des fichiers de la production, aucun accès aux identifiants ni au réseau d'administration de la production, limites de CPU et de mémoire qui préservent les ressources de la production. **[C2+]** Non admis.
  - Aucun job de construction ou de test n'accède au **socket Docker**, aux volumes, aux identifiants ou au réseau d'administration de la production. L'accès au démon Docker, y compris par l'appartenance d'un compte au groupe `docker`, équivaut à un accès administrateur à l'hôte : un compte « non privilégié » qui y accède ne l'est pas.
- **Runners auto-hébergés** : admis aux conditions suivantes, toutes obligatoires : runner **éphémère** (un environnement neuf par job, détruit à la fin du job) ; rattaché **uniquement à des dépôts privés**, par un groupe de runners restreint aux dépôts désignés — jamais à un dépôt public, où une pull request externe exécuterait du code arbitraire ; aucune réutilisation d'espace de travail, de cache ou de volume d'un job à l'autre sans contrôle d'intégrité.
- **Déploiement = job distinct** : le déploiement s'exécute dans un job séparé, après la réussite des étapes 1 à 7, dans un environnement de déploiement protégé (approbation [C2+], branches autorisées) qui seul reçoit les secrets de production. Il ne réutilise ni l'espace de travail ni le runner des jobs de test ; il ne consomme que l'artefact signé produit en amont, dont il vérifie la signature et la provenance.
- **Policy-as-code** : les règles de déploiement (image signée, non-root, registre privé, labels requis, limites de ressources) sont exprimées en politiques exécutables — une règle de déploiement qui ne vit que dans un document finit contournée. **[MUST · C1]** vérifiées dans le pipeline (Conftest ou équivalent) ; **[MUST · C2]** vérifiées dans le pipeline et au déploiement ; **[MUST · C3]** imposées par un contrôleur d'admission (Kyverno, OPA Gatekeeper ou équivalent).
- **Rétention des preuves** : SBOM, signatures, attestations et logs de pipeline des releases sont conservés sur la durée de rétention contractuelle (par défaut : la durée de vie de la release + 12 mois) — c'est ce qui rend un incident de supply chain investigable a posteriori.

## 2. Infrastructure as Code — tout, sans exception

- Toute ressource (hôte, cluster, réseau, pare-feu, DNS, structure des secrets, alertes, dashboards) est déclarée en code versionné, à tous les niveaux : un hôte unique C1 se provisionne par Ansible ou OpenTofu, jamais à la main.
- **Une modification à la main en production est un incident, pas un raccourci** — détectée par drift-detection et annulée.
- Revue obligatoire des plans (`tofu plan`, `ansible-playbook --check --diff`, diff Helm) avant apply ; apply uniquement par le pipeline.
- **Aucun secret dans les sorties de revue** : toute tâche Ansible qui manipule un secret (gabarit de configuration, variable chiffrée) porte `diff: false` et `no_log: true` ; un plan OpenTofu marque les valeurs secrètes `sensitive`. La revue des différences non sensibles est conservée.

## 3. Environnements (selon le niveau)

| Environnement | Règle | C1 | C2 | C3 |
|---|---|---|---|---|
| Développement | Données fictives générées | Oui | Oui | Oui |
| Préview éphémère | Créée par PR, détruite au merge, données fictives (§8) | [SHOULD] | [MAY] | [MAY] |
| Pré-production | **Exclusivement données anonymisées** ; recettes et tests de charge s'y déroulent ; isolée de la production (hôte ou compte distinct) | Non applicable | Oui | Oui |
| Production | Seul environnement avec données réelles ; accès en écriture réservé au pipeline | Oui | Oui | Oui |
| Site de reprise (DR) | Alimenté par réplication ; bascule exercée et chronométrée contre le RTO | Non applicable | Non applicable | Oui |

- **[C1]** En l'absence de pré-production, la recette se déroule sur l'environnement éphémère de l'étape 7 ou sur une préview ; aucune donnée réelle n'y est copiée.
- **[C1, C2]** En l'absence de site de reprise, la continuité repose sur les sauvegardes immuables externes et sur la reconstruction de l'hôte par l'IaC, dans le RTO déclaré (`08-exploitation-observabilite.md` §4).

## 4. Secrets

- Injectés **à l'exécution** — jamais dans le code, les images ou les fichiers d'environnement versionnés en clair.
- **[C1]** Gestionnaire de secrets de la plateforme CI (secrets d'environnement à portée restreinte) ou fichiers chiffrés versionnés (SOPS + age), déchiffrés au déploiement uniquement.
- **[C2+]** Coffre-fort (OpenBao ou équivalent).
- Rotation automatisée **[C3]**, planifiée et tracée **[C1, C2]** ; expirations (certificats, jetons) alertées à **J-30** à tous les niveaux — jamais découvertes à l'expiration.

## 5. Hébergement et orchestration (selon le niveau)

**Règles communes à tous les niveaux** :

- Images minimales, exécutées en **non-root**, issues d'un registre privé, signées et vérifiées au déploiement.
- Réseau **default-deny** : seul le point d'entrée (reverse proxy) est exposé ; tout nouveau flux réseau est une PR sur l'IaC avec justification.
- Base de données et cache **jamais exposés hors réseau privé** ; interface d'administration de l'orchestrateur jamais exposée publiquement.
- Durcissement de l'hôte selon le **benchmark CIS** du système retenu, vérifié en continu ; accès SSH par clé uniquement, sans connexion root.
- Capacité : revue mensuelle (CPU/RAM/stockage/connexions base) [C2+], trimestrielle [C1].

**Cible par niveau** :

| Niveau | Cible d'hébergement | Point d'entrée |
|---|---|---|
| **C1** | Hôte unique (VPS ou VM) ; conteneurs orchestrés par **Docker Compose** ; un réseau Docker interne par plateforme ; provisionnement et déploiement par Ansible depuis le job de déploiement du pipeline. Plusieurs plateformes C1 peuvent partager l'hôte de production (`00-classification-plateformes.md` §6) ; la CI s'exécute par défaut ailleurs, sauf exception C1 approuvée par ADR (§1 bis). | Reverse proxy NGINX unique (TLS 1.3, en-têtes de sécurité, limitation de débit), certificats automatisés (ACME) |
| **C2** | Production et pré-production sur des hôtes ou comptes distincts ; conteneurs (Docker Compose ou Kubernetes [MAY]) | Idem C1 ; pare-feu applicatif (WAF) [SHOULD] |
| **C3** | Architecture de référence : **Kubernetes en haute disponibilité**, durci CIS ; politiques de pods restrictives ; admission des seules images signées (§1 bis) ; pooling de connexions dimensionné avant tout changement d'auto-scaling. Une alternative est admise par ADR si elle démontre les mêmes objectifs (voir ci-dessous) | Contrôleur d'entrée maintenu ou Gateway API (`09-toolchain.md` §4) ; WAF |

**Haute disponibilité C3 — ce que recouvre « trois nœuds »** : un plan de contrôle à trois membres (quorum etcd ou équivalent) ; au moins trois nœuds d'exécution répartis sur **au moins deux domaines de panne** (zones, salles ou sites distincts) ; un stockage persistant répliqué qui survit à la perte d'un nœud ; un point d'entrée redondant (au moins deux instances, adresse flottante ou équilibreur). La perte d'un nœud ou d'un domaine de panne ne doit ni interrompre le service au-delà du RTO, ni perdre de données au-delà du RPO — ce sont ces objectifs, avec la souveraineté et la confidentialité exigées par le client, qui décident du choix technique.

- **Panneau de déploiement** (outil à interface graphique qui centralise construction, secrets et routage) : son usage exige une **ADR** qui démontre, pour l'usage réel prévu, que la configuration reste versionnée et reconstructible depuis Git, que les contrôles de la CI (§1) restent bloquants avant tout déploiement, que les secrets sont maîtrisés (§4), que chaque déploiement est tracé, et que le service se reconstruit sans l'interface. Sans ADR approuvée, il n'est pas utilisé.

## 6. Supply chain (résumé opérationnel — détail dans `06-securite-developpeur.md` §5)

Lockfiles commités · audit de dépendances bloquant à chaque build · quarantaine 7 jours des mises à jour non correctrices · SBOM par build · scan Trivy (critique/haute bloquant) · scripts post-install désactivés · SHA-pinning des actions CI.

## 7. Mesure de la chaîne : métriques DORA

Suivies par trimestre, tendance présentée en comité technique — c'est la mesure objective de la santé de la chaîne, pas un jugement individuel :

| Métrique | Ce qu'elle mesure |
|---|---|
| Fréquence de déploiement | Capacité à livrer petit et souvent |
| Lead time (commit → prod) | Fluidité de la chaîne |
| Taux d'échec de changement | Qualité des releases |
| MTTR (temps de rétablissement) | Efficacité de la réponse aux incidents |

Une dégradation de tendance sur deux trimestres déclenche une action en rétrospective.

## 8. Environnements éphémères ([SHOULD · C1], [MAY · C2+])

Quand la stack le permet, un environnement de préview par PR (déployé automatiquement, détruit au merge) : la revue se fait sur du réel, pas sur des captures. Données fictives exclusivement.

## Definition of Done — DevOps

DoD commune + : environnements et hébergement conformes au niveau de la plateforme ; IaC mergée et appliquée par pipeline ; drift nul ; alertes + runbook créés pour tout nouveau composant ; sauvegarde du nouveau composant intégrée au test de restauration ; documentation d'exploitation à jour.
