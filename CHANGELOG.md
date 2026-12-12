# Changelog du corpus

## v2.0.0 — 12 décembre 2026

> **Motif** : la v1.x imposait les mêmes exigences à toutes les plateformes. Un outil interne hébergé sur un hôte unique se retrouvait hors standard dès sa conception (Kubernetes trois nœuds, site de reprise, quatre environnements, write-ahead généralisé), et chaque projet de petite taille ouvrait des dérogations en série — ce que le corpus qualifie lui-même de sujet de refonte (`17-registre-risques-derogations.md` §4). La v2.0 rend le standard **proportionné au niveau de criticité et au type de plateforme**, sans affaiblir les invariants.
>
> **Impact** : changement majeur. Aucune exigence n'est retirée pour les plateformes C3 ; des exigences deviennent non applicables aux niveaux C1 et C2 ; de nouvelles exigences s'appliquent à tous (classification, runners auto-hébergés, secrets hors du code comme invariant, profils mobile et site).
>
> **Entrée en vigueur** : immédiate pour tout nouveau projet. Projets existants : classification et mise à jour de la matrice d'adoption à la **prochaine porte** (`GUIDE-MIGRATION-V2.md`).
>
> **Preuve attendue** : `/docs/classification.md` approuvé (`ACS-PRJ-001`) et matrice d'adoption au format v2.0 (colonne Niveaux, statuts `non applicable (niveau)` / `non applicable (profil)` / `écart léger`).

### Added

- `00-classification-plateformes.md` : niveaux de criticité **C1** (outil interne), **C2** (plateforme client ou publique), **C3** (système critique ou souverain) ; grille de classement à cinq critères avec règle du maximum ; profils de plateforme **P-WEB, P-API, P-FRONT, P-MOB, P-SITE, P-DATA, P-SIG** avec contrôles retirés et activés ; matrice d'applicabilité par niveau (source d'autorité) ; équipe minimale et ordre de grandeur d'infrastructure par niveau ; contrôle `ACS-PRJ-001` ; gabarit `/docs/classification.md`.
- Convention de marquage **[C2+]** / **[C3]**, combinable avec [MUST]/[SHOULD]/[MAY] ; statuts de matrice `non applicable (niveau)`, `non applicable (profil)` et `écart léger`.
- `07` §1 bis : conditions d'usage des **runners auto-hébergés** (éphémères, dépôts privés uniquement, compte non privilégié, limites de ressources, aucun accès aux secrets de production hors déploiement).
- `07` §5 : cible d'hébergement par niveau (C1 hôte unique + Docker Compose + Ansible ; C2 production et pré-production séparées ; C3 Kubernetes 3 nœuds HA) et règles communes (non-root, default-deny, CIS, SSH par clé). Un orchestrateur tout-en-un à interface graphique n'est pas retenu sans ADR.
- `09` §1 bis : table d'outillage **mobile** (Kotlin, Swift, Flutter) et **site statique / CMS** ; référentiel OWASP MASVS pour le profil mobile.
- `09` §4 : règle de **revue trimestrielle datée** des versions minimales de sécurité.
- `17` §3 : **deux circuits de dérogation** — écart léger (règle [SHOULD] ou écart temporaire ≤ 30 jours, une ligne dans la matrice) et dérogation ADR ; un invariant ne se déroge que par ADR.
- `GUIDE-MIGRATION-V2.md` : procédure de passage des projets existants.
- `acs-dev-guard` : étape 0 (lecture du niveau et du profil, défaut C2 si absent), routage vers le document 00, cas d'évaluation `applicabilite-niveau-c1`.

### Changed

- **Invariants** (README) : ramenés à six règles valables à toute taille — Zero Trust, journalisation, chaîne d'approvisionnement, sauvegardes immuables (avec copie hors de l'hôte), **secrets hors du code** (nouvel invariant), supervision hors production. La défense en profondeur à trois niveaux et l'audit write-ahead deviennent des exigences graduées ; l'outbox s'applique dès qu'une plateforme publie des événements.
- `04` : outbox conditionnée à l'existence d'événements asynchrones ; audit gradué (append-only partout, write-ahead + WORM en C2+, refus 503 en C3) ; niveau base de la défense en profondeur obligatoire en C3 et pour tout multi-tenant.
- `07` : environnements par niveau (2 / 3 / 4) ; étape 7 du pipeline sur environnement éphémère en C1 ; bleu/vert ou canary réservé au C3 ; SLSA L2 à tous les niveaux, L3 en cible C3 ; policy-as-code graduée ; secrets C1 par la plateforme CI ou SOPS + age.
- `08` : pile de supervision graduée ; SLO et budget d'erreur en C2+ ; RPO/RTO de référence par niveau ; restauration trimestrielle en C1 ; reconstruction de l'hôte par IaC exercée annuellement en C1/C2 à la place de la bascule DR ; astreinte par niveau.
- `05`, `06`, `12`, `14`, `16`, `18`, `01`, `MATRICE-ADOPTION` : alignement sur les niveaux (ASVS L1/L2/L2+L3, threat model, jalon de charge, classification à J0 et revalidation à chaque porte, fréquence d'auto-audit, golden paths par profil et paramétrés par niveau, colonne Niveaux).
- Parcours interactif : six invariants, niveaux et profils au module d'accueil, questions de quiz précisées par niveau (réponses inchangées), trois termes ajoutés au lexique.

### Security

- `09` : version minimale de NGINX portée de 1.25 (branche non maintenue) à **1.30.6** (branche stable 1.30) ; le contrôleur communautaire **ingress-nginx**, retiré par Kubernetes en mars 2026, est proscrit.

## v1.2.1 — 11 juillet 2026

> **Motif** : le repère calendaire (Jour 1 / Semaine 1 / Mois 1) dans le parcours d'onboarding suggérait un rythme imposé, alors que le principe du corpus est un parcours auto-rythmé (voir `parcours-acs`, terminaison conditionnée aux objectifs, pas à une date). **Impact** : terminologie uniquement, aucune règle [MUST]/[SHOULD]/[MAY] modifiée. **Entrée en vigueur** : immédiate. **Preuve attendue** : aucune (changement rédactionnel).

### Changed

- **README** : table « Parcours du nouveau développeur » — colonne `Jour` → `Temps`, repères `J1`/`J1–J2`/`Semaine 2`… remplacés par une séquence relative `T1`…`T6` ; titre de section « ordre de lecture imposé » → « ordre de lecture recommandé, à ton rythme ».
- **01-onboarding-developpeur.md** : titres de section `Jour 1` / `Semaine 1` / `Mois 1` → `T1` / `T2` / `T3` ; les échéances de conformité opérationnelles (revue d'accès à J+30, revue de rôle sous 5 jours ouvrés) sont **conservées inchangées** — ce sont des délais de sécurité, pas un rythme d'apprentissage.

## v1.2 — 10 juillet 2026

> **Entrée en vigueur** : immédiate pour tout nouveau projet. Projets existants : mise en conformité exigée à la **prochaine porte** du cycle de vie (`12-cycle-de-vie-projet.md`).
>
> **Action requise (projets existants)** : adopter la nouvelle `MATRICE-ADOPTION.md` à IDs de contrôle `ACS-*` — reporter les statuts existants dans le nouveau format (statuts, preuves, liens, responsables) et la faire revalider à la prochaine porte. Créer les registres de risques et de dérogations (doc 17) ; toute dérogation à un [MUST] en cours doit y être régularisée (ADR, contrôle compensatoire, date de résorption, approbateur humain).

### Added

- `16-cartographie-controles-internationaux.md` : **registre des contrôles ACS** — IDs stables `ACS-<DOMAINE>-NNN`, exigence, preuve attendue, responsable, fréquence, seuil d'acceptation, et **mapping vers les référentiels internationaux** (NIST SSDF, OWASP SAMM/ASVS/Top 10, SLSA/Sigstore/SBOM, CIS, ISO 27001, SOC 2, NIST CSF 2.0, WCAG 2.2 AA, DORA/SRE, cadre légal local).
- `17-registre-risques-derogations.md` : registre vivant des risques (probabilité×impact, propriétaire, plan éviter/réduire/transférer/accepter daté) et des dérogations (contrôle `ACS-*`, ADR, contrôle compensatoire, date de résorption, approbateur humain) ; règles : risque sans plan daté = vœu, dérogation expirée = non-conformité signalée, revue à chaque COPROJ/comité sécurité, alimentation depuis l'auto-audit et les postmortems.
- `18-platform-engineering.md` : golden paths (templates de dépôt pré-conformes : pipeline 8 étapes, scan de secrets, policies, gabarits inclus), templates versionnés et propagés, catalogue de services interne (propriétaires, SLO, runbooks, dépendances), conformité automatisée (policy-as-code, preuves de la matrice générées par CI), métriques d'adoption ; tout écart au golden path = ADR.
- `19-gouvernance-ia-et-agents.md` : usages permis/interdits des assistants IA (jamais de secret, de donnée réelle ni de code client vers un service non approuvé), traçabilité (le mergeur est l'auteur responsable), dépendances hallucinées/typosquatting → processus supply chain, agents MCP (OAuth 2.1+PKCE, périmètre ⊆ mandant, outils annotés par risque, confirmation humaine `ACS-IA-001`, anti tool-poisoning `ACS-IA-002`, journalisation unifiée, revue hebdo), anti prompt-injection, décision humaine obligatoire, limites des outillages « dev guard ».
- `PROPOSITIONS-ENRICHISSEMENT-AUDIT-INTERNATIONAL.md` : instructions d'enrichissement du corpus (mission exécutée en v1.2 — conservé comme trace).
- **README** : sections **Cartographie internationale** (référentiels cibles par document) et **Maturité d'adoption** (niveaux 1 Socle / 2 Auditable / 3 International, avec preuves).

### Changed

- **README** : doctrine du **standard vivant** — corpus évolutif, versionné, relu humainement, amendé par PR tracée à partir des audits, incidents, retours de projet, changements réglementaires et nouvelles menaces ; gouvernance précisée (motif, impact, date d'entrée en vigueur et preuves attendues pour toute mise à jour).
- **MATRICE-ADOPTION.md** : transformée en **outil d'audit** — colonnes contrôle `ACS-*`, exigence, statut (`conforme` / `partiel` / `non conforme` / `non applicable` / `dérogation ADR`), preuve, lien preuve, responsable, fréquence, référentiel, prochaine revue ; revalidée à chaque porte.
- **14-auto-audit** : renforcé — **revue croisée par pair** (l'auditeur d'un domaine n'est jamais son constructeur), **méthode d'échantillonnage** (≥ 10 éléments ou 10 %), **evidence log** versionné par trimestre (preuve attendue/fournie/lien/statut/responsable), scoring aligné sur les IDs `ACS-*`, comparaison avec le trimestre précédent et **dashboard de remédiation** (écarts ouverts, âge, sévérité, propriétaire).
- **01, 02, 03, 04, 05, 08, 09, 10, 11, 12, 13, 15** : enrichissements ciblés vers l'auditabilité — 01 : cycle Joiner/Mover/Leaver, revue d'accès J+30, checklist poste de travail ; 02 : seuils mesurables, SAST/SCA par criticité ; 03 : CODEOWNERS, labels de risque PR, checklist PR ; 04 : C4/data-flow/trust boundaries, fitness functions, exigences multi-tenant ; 05 : matrice exigence→test→preuve, tests de résilience/migration/rollback ; 08 : catalogue SLI/SLO, incident commander, exercices réguliers ; 09 : critères d'acceptation d'un outil, OpenSSF Scorecard ; 10 : nouveaux gabarits (threat model, registres, evidence log, checklist PR, release/rollback plan, DPIA, acceptation MCO) ; 11 : OAuth2/OIDC, BOLA/BFLA, compatibilité des schémas, anti-abus ; 12 : RACI par jalon, paquet de preuves par porte, audit readiness ; 13 : catalogue de service, plan de fin de vie, réversibilité testée ; 15 : data owner/steward, lineage, DPIA, vérification d'effacement.

### Security

- **06-securite-developpeur** : niveau cible **OWASP ASVS par criticité** applicative, **security champions** et rituels de revue sécurité, scoring des CVE par **CVSS + EPSS + exposition réelle** (sources primaires), **threat model léger mais versionné** par fonctionnalité majeure, contrôles spécifiques IA (prompt injection, tool poisoning, validation humaine, journalisation).
- **07-cicd-supply-chain** : objectif **SLSA L2 → L3** par maturité, **provenance et attestations** de build, build isolé sur **runners éphémères**, **policy-as-code** (OPA/Conftest/Kyverno ou équivalent), **rétention** des artefacts, SBOM et preuves de signature.

## v1.1 — 10 juillet 2026

Suite à la revue de complétude (`REVUE-COMPLETUDE-2026-07-10.md`) :

- **Nouveaux documents** : 11-conception-api, 12-cycle-de-vie-projet, 13-vie-du-produit-mco, 14-auto-audit, 15-gouvernance-des-donnees, MATRICE-ADOPTION.
- **02** : dates/UTC, monnaie sans flottant, concurrence et idempotence, complexité/commentaires/TODO, accessibilité WCAG 2.2 AA, code généré par IA.
- **03** : SemVer et releases, signature des commits, scan de secrets pre-commit, procédure de fuite de secret.
- **04** : doctrine de résilience (timeouts, retries, circuit breakers), doctrine de cache, identifiant de corrélation.
- **05** : données de test, tests de contrat, budget de performance en CI.
- **06** : mots de passe Argon2id, crypto agility, classification des données, mapping OWASP Top 10 → contre-mesures.
- **07** : métriques DORA, environnements éphémères.
- **08** : astreinte, FinOps.
- **10** : gabarit `/docs/toolchain.md`.
- **README** : convention de niveaux d'exigence [MUST]/[SHOULD]/[MAY], parcours par rôle (DevOps, QA, Sécurité), index à 16 documents.

## v1.0 — 10 juillet 2026

Corpus initial (11 documents), dérivé d'une offre technique de référence v1.0 et des manuels du standard ACS Groupe (dev-devops-securite, tests-recette, security-md).
