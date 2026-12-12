# Standards de développement ACS Groupe

[![CI](https://github.com/ACS-Access-Technology/standards-acs-groupe/actions/workflows/ci.yml/badge.svg)](https://github.com/ACS-Access-Technology/standards-acs-groupe/actions/workflows/ci.yml)

| | |
|---|---|
| **Statut** | Standard interne ACS Groupe — applicable à tout projet de plateforme, selon son niveau de criticité et son profil |
| **Public** | Développeurs, DevOps/SRE, Sécurité, QA — et tout nouvel arrivant |
| **Version** | 2.0.0 — Décembre 2026 (voir `CHANGELOG.md` et `GUIDE-MIGRATION-V2.md`) |
| **Portée** | Indépendant de la stack et du type de plateforme : tout langage, tout framework, tout SGBD, tout hébergeur ; application web, API, client riche, mobile, site, données, SIG |
| **Origine** | Consolidé depuis le référentiel ACS Groupe et éprouvé en conditions réelles de production |

Ce corpus est **contractuel, pas indicatif** : un travail qui ne satisfait pas les Definition of Done n'est pas terminé, quel que soit le temps investi. En cas de conflit entre vitesse et standard, le standard gagne.

**Niveaux d'exigence** : toute règle du corpus est **obligatoire [MUST]** sauf marquage explicite **[SHOULD]** (recommandée — l'écart se justifie en une phrase en revue) ou **[MAY]** (optionnelle). Une dérogation à un [MUST] exige une ADR approuvée, sauf écart léger dans les conditions strictes de `17-registre-risques-derogations.md` §3.

**Proportionnalité** : chaque plateforme est classée à J0 selon un **niveau de criticité** — C1 (outil interne), C2 (plateforme client ou publique), C3 (système critique ou souverain) — et un ou plusieurs **profils** (application web, API, client riche, mobile, site, données, SIG). Une règle sans marquage de niveau s'applique à tous les niveaux ; une règle marquée **[C2+]** s'applique aux niveaux C2 et C3, une règle marquée **[C3]** au seul niveau C3. Une règle hors du niveau ou du profil du projet est `non applicable` : ce n'est pas une dérogation. La référence d'applicabilité est `00-classification-plateformes.md`.

**Standard vivant** : ce corpus n'est pas statique. Il évolue avec les audits, incidents, retours de projet, nouvelles menaces, évolutions réglementaires et pratiques internationales. Une règle obsolète se révise ; une règle insuffisante se renforce ; une exception répétée devient un sujet de refonte. Toute évolution est versionnée, relue humainement, tracée dans `CHANGELOG.md` et reliée à des preuves quand elle touche un contrôle auditable.

## Parcours du nouveau développeur (ordre de lecture recommandé, à ton rythme)

| Temps | Lire | Objectif |
|---|---|---|
| T1 | `00-classification-plateformes.md` + `01-onboarding-developpeur.md` | Niveau et profil de ton projet ; accès, environnement, interdictions absolues |
| T2 | `02-standards-de-code.md` + `03-workflow-git-revues.md` | Écrire et livrer du code conforme |
| T3 | `04-regles-architecture.md` + `11-conception-api.md` | Les règles bloquantes vérifiées en CI |
| T4 | `05-strategie-tests.md` + `06-securite-developpeur.md` | Tester et sécuriser comme on code |
| T5 | `07-cicd-supply-chain.md` + `08-exploitation-observabilite.md` | Le chemin jusqu'à la production |
| T6 | `12-cycle-de-vie-projet.md` + `13-vie-du-produit-mco.md` + `15-gouvernance-des-donnees.md` | Où le travail s'insère, et ce qui vit après la prod |
| Référence | `09-toolchain.md` + `10-gabarits.md` + `14-auto-audit.md` + `MATRICE-ADOPTION.md` | Outils, gabarits, vérification |

**Parcours par rôle** (mêmes documents, ordre différent) :

- **DevOps/SRE** : 00 → 01 → 07 → 08 → 04 → 13 → 06 → 14
- **QA** : 00 → 01 → 05 → 12 (Definition of Ready) → 04 → 14 → 15
- **Sécurité** : 00 → 01 → 06 → 14 → 04 → 07 → 15 → 10 (SECURITY.md)

## Index du corpus

| Document | Contenu |
|---|---|
| `00-classification-plateformes.md` | Niveaux de criticité C1/C2/C3, grille de classement, profils de plateforme, matrice d'applicabilité, équipe minimale |
| `01-onboarding-developpeur.md` | Parcours d'arrivée T1 / T2 / T3, checklists d'accès |
| `02-standards-de-code.md` | Formatage, typage, analyse statique, dates/monnaie/concurrence, a11y, code IA |
| `03-workflow-git-revues.md` | Trunk-based, Conventional Commits, PR, revues, SemVer, secrets dans Git |
| `04-regles-architecture.md` | Couches, modules, outbox, migrations, audit write-ahead, résilience, cache, corrélation |
| `05-strategie-tests.md` | Pyramide, critères d'entrée/sortie, anomalies, contrats, budget de performance |
| `06-securite-developpeur.md` | Interdictions, revue sécurité, crypto, supply chain, incidents, IA/MCP, mapping OWASP |
| `07-cicd-supply-chain.md` | Pipeline bloquant, IaC, SBOM, signature, rollback, DORA |
| `08-exploitation-observabilite.md` | SLO, alertes/runbooks, sauvegardes immuables, postmortems, astreinte, arbitrages |
| `09-toolchain.md` | Table d'équivalences par écosystème + déclinaison canonique PHP/Laravel |
| `10-gabarits.md` | 17 gabarits : ADR, runbook, postmortem, anomalie, SECURITY.md, toolchain, threat model, registres, evidence log, checklist PR, release/rollback plan, DPIA, acceptation MCO |
| `11-conception-api.md` | Erreurs RFC 9457, pagination, idempotence, rate limit, webhooks, dépréciation |
| `12-cycle-de-vie-projet.md` | Portes J0→J(n+3), Definition of Ready, changements de périmètre, registres |
| `13-vie-du-produit-mco.md` | SemVer, circuits de changement, EOL, SLA, migration de données, réversibilité |
| `14-auto-audit.md` | Checklist trimestrielle par preuve : accès, config, audit trail, sauvegardes, dette |
| `15-gouvernance-des-donnees.md` | Classification, finalités, rétentions, droits des personnes, anonymisation |
| `16-cartographie-controles-internationaux.md` | Registre des contrôles ACS (IDs, preuves, responsables) + mapping vers les référentiels internationaux |
| `17-registre-risques-derogations.md` | Risques, dérogations, contrôles compensatoires, dates de résorption |
| `18-platform-engineering.md` | Golden paths, templates, catalogue de services, conformité automatisée |
| `19-gouvernance-ia-et-agents.md` | IA et agents : usages permis, données interdites, validation humaine, audit |
| `MATRICE-ADOPTION.md` | Outil d'audit par projet : contrôles, statuts, preuves, responsables — revalidé à chaque porte |
| `GUIDE-MIGRATION-V2.md` | Passage des projets existants de la v1.x à la v2.0 |
| `PROPOSITIONS-ENRICHISSEMENT-AUDIT-INTERNATIONAL.md` | Instructions d'enrichissement (mission exécutée en v1.2 — conservé comme trace) |

## Les invariants non négociables (tous niveaux, tous profils, tous projets)

1. **Zero Trust** : tout accès à une ressource protégée est authentifié, autorisé et journalisé — y compris ceux des rôles techniques et des outils tiers. Les accès anonymes sont explicitement déclarés et limités aux ressources publiques ; ils restent journalisés et soumis à limitation de débit.
2. **Journalisation** : aucune action d'écriture sans trace d'audit, en journal append-only.
3. **Chaîne d'approvisionnement maîtrisée** : lockfiles, audits bloquants, SBOM, quarantaine, signatures.
4. **Sauvegardes immuables anti-rançongiciel** : règle 3-2-1 avec verrou d'écriture et une copie hors de l'hôte de production ; c'est la restauration testée qui constitue la garantie.
5. **Secrets hors du code** : jamais en clair dans le code, les images ni les fichiers versionnés ; injectés à l'exécution. Un fichier chiffré versionné (SOPS + age) est admis ; sa clé de déchiffrement n'est jamais versionnée.
6. **Supervision hors production** : la production est observée depuis l'extérieur d'elle-même.

Les exigences qui dépendent de la taille et de l'enjeu de la plateforme — défense en profondeur à trois niveaux, audit write-ahead, environnements, orchestration, site de reprise, astreinte — sont graduées par niveau dans `00-classification-plateformes.md` §5. L'outbox transactionnelle s'applique à toute plateforme qui publie des événements asynchrones.

## Cartographie internationale

Le corpus est rapproché des référentiels reconnus — le détail contrôle par contrôle est dans `16-cartographie-controles-internationaux.md` :

| Référentiel | Ce qu'il couvre dans le corpus |
|---|---|
| NIST SSDF (SP 800-218) | Développement sécurisé : docs 02, 03, 06, 07 |
| OWASP SAMM / ASVS / Top 10 | Maturité et exigences applicatives : docs 04, 06, 11, 14 |
| SLSA / Sigstore / SBOM (CycloneDX) | Intégrité de la chaîne de build : doc 07 |
| CIS Controls / Benchmarks | Durcissement : docs 07, 08 |
| ISO/IEC 27001:2022 · SOC 2 TSC | Management de la sécurité, preuves d'audit : docs 06, 14, 16, MATRICE |
| NIST CSF 2.0 | Gouverner → rétablir : docs 06, 08, 13, 17 |
| WCAG 2.2 AA | Accessibilité : doc 02 §11 |
| DORA / SRE | Performance de livraison, SLO, error budget : docs 07, 08 |
| Cadre légal local | Données personnelles, cybersécurité : doc 15 — jamais recopié d'un autre pays |

## Maturité d'adoption (par projet)

La maturité mesure **la qualité de la preuve**, indépendamment du niveau de criticité : une plateforme C1 peut être au niveau de maturité 3, une plateforme C3 au niveau 1.

| Niveau | Critère | Preuve |
|---|---|---|
| **1 — Socle** | Interdictions absolues + pipeline bloquant + matrice remplie à J3 | Matrice d'adoption initiale |
| **2 — Auditable** | Chaque contrôle [MUST] a une preuve datée et un responsable ; auto-audit trimestriel tenu | Evidence log + restitutions d'auto-audit |
| **3 — International** | Mapping référentiels tenu (doc 16), revue croisée par pair, dérogations toutes résorbées ou compensées | Audit externe / due diligence passés sans écart majeur |

## Gouvernance du standard

- Le **dossier d'architecture technique du projet est la loi**. Deux circuits de dérogation existent (`17-registre-risques-derogations.md` §3) : l'**écart léger**, encadré (évaluation du risque, mesure compensatoire, propriétaire, échéance, approbateur proportionné), pour une règle [SHOULD] ou un écart temporaire d'au plus 30 jours à une règle [MUST] hors autorisation, secrets, isolation et audit ; l'**ADR**, approuvée par le responsable technique et versionnée dans `/docs/adr/`, pour toute dérogation plus longue à un [MUST] et pour toute dérogation à un invariant.
- Un agent IA **propose**, un humain **décide** : aucun engagement public, aucune dérogation au standard n'est validé par un agent seul.
- **Amélioration continue** : toute leçon apprise sur un projet est proposée en mise à jour du document concerné au responsable technique. Les modifications du corpus passent par PR revue et sont tracées dans `CHANGELOG.md` ; revue complète du corpus une fois par an.
- **Évolution contrôlée** : le standard est un produit documentaire maintenu. Les audits, postmortems, CVE majeures, changements de loi, changements de stack et écarts récurrents déclenchent une proposition d'amendement. Une mise à jour du standard indique toujours son motif, son impact, sa date d'entrée en vigueur et les preuves attendues.
- En début de projet, l'équipe **classe la plateforme** (`/docs/classification.md`, gabarit dans `00-classification-plateformes.md` §8), produit la **déclinaison concrète** de la toolchain (`/docs/toolchain.md`, gabarit dans `10-gabarits.md` §7) et copie `MATRICE-ADOPTION.md` dans le dépôt : la matrice est revalidée à chaque porte du projet.
