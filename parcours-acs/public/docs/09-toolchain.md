# 09 — Toolchain : table d'équivalences par écosystème

> Le standard énonce des **fonctions** ; chaque projet retient les **outils** de sa stack et les consigne dans son `/docs/toolchain.md` (produit en début de projet — c'est un livrable, pas une option). Les outils cités sont des exemples canoniques, non exhaustifs.

## 1. Table d'équivalences par langage

| Fonction | PHP | JavaScript / TypeScript | Python | Java / Kotlin | Go | .NET (C#) |
|---|---|---|---|---|---|---|
| Formatage | Pint / PHP-CS-Fixer | Prettier / Biome | Black / Ruff format | ktlint / Spotless | gofmt | dotnet format |
| Lint | PHPCS | ESLint / Biome | Ruff | Detekt / Checkstyle | golangci-lint | Roslyn analyzers |
| Analyse statique / typage | PHPStan, Psalm | tsc strict | mypy / Pyright strict | compilateur + Error Prone | vet + staticcheck | nullable enable + analyzers |
| Tests | Pest / PHPUnit | Vitest / Jest | pytest | JUnit 5 / Kotest | testing + testify | xUnit / NUnit |
| Mutation testing | Infection | Stryker | mutmut / cosmic-ray | Pitest | go-mutesting | Stryker.NET |
| Tests d'architecture | Deptrac | dependency-cruiser | import-linter | ArchUnit | go-arch-lint | ArchUnitNET / NetArchTest |
| Verrouillage dépendances | composer.lock | package-lock / pnpm-lock | uv.lock / poetry.lock | Gradle lockfile | go.sum | packages.lock.json |
| Audit dépendances | composer audit | npm audit / osv-scanner | pip-audit / osv-scanner | OWASP Dep-Check | govulncheck | dotnet list --vulnerable |
| E2E web / mobile | — | Playwright / Cypress | Playwright | Playwright / Selenium | — | Playwright |

## 1 bis. Mobile et sites

| Fonction | Android (Kotlin) | iOS (Swift) | Multiplateforme (Flutter / Dart) | Site statique / CMS |
|---|---|---|---|---|
| Formatage / lint | ktlint, Detekt, Android Lint | swift-format, SwiftLint | dart format, dart analyze (lints stricts) | Prettier ; lint du langage de thème |
| Tests | JUnit 5, Espresso | XCTest, XCUITest | flutter test, integration_test | Playwright (parcours clés) |
| Verrouillage dépendances | Gradle lockfile | Package.resolved | pubspec.lock | lockfile du gestionnaire de paquets ; versions de CMS et d'extensions figées |
| Audit dépendances | OWASP Dep-Check, osv-scanner | osv-scanner | osv-scanner | osv-scanner ; bulletin de sécurité du CMS |
| Sécurité applicative | MobSF (analyse du binaire), référentiel OWASP MASVS | MobSF, OWASP MASVS | MobSF, OWASP MASVS | En-têtes vérifiés par outil (`14-auto-audit.md`) |
| Publication | Signature d'application, Play Console par le pipeline | Signature, App Store Connect par le pipeline | Les deux | Déploiement par le pipeline uniquement |

## 2. Fonctions indépendantes du langage

| Fonction | Outils canoniques |
|---|---|
| SBOM | Syft, CycloneDX |
| Scan d'images | Trivy, Grype |
| Signature d'artefacts | cosign, Sigstore |
| DAST | OWASP ZAP |
| Secrets | OpenBao / Vault |
| Reverse proxy / bordure | NGINX (branche stable maintenue) ; contrôleur d'entrée NGINX maintenu par F5 ou implémentation de Gateway API sous Kubernetes |
| Orchestration | Docker Compose [C1, C2] ; Kubernetes en haute disponibilité, architecture de référence [C3] (`07-cicd-supply-chain.md` §5) |
| Provisionnement IaC | Ansible, OpenTofu |
| SIEM | Wazuh [C3] |
| Observabilité | OpenTelemetry (standard quelle que soit la stack), SigNoz |
| Suivi d'erreurs | Sentry (repli auto-hébergé) |
| Disponibilité | Uptime Kuma (tous niveaux, hors de l'hôte de production) |
| Charge | k6, Gatling, Locust |
| Qualité continue | SonarQube / SonarCloud (le service cloud n'analyse que le code, jamais les données) |

## 3. Exigence base de données

L'exigence est **l'isolation vérifiable au niveau du moteur** : RLS PostgreSQL, Row-Level Security SQL Server, politiques Oracle VPD, règles équivalentes MySQL/MariaDB via vues ou proxy. Si le moteur retenu ne sait pas le faire, le dossier d'architecture doit justifier le mécanisme compensatoire.

## 4. Exemple de déclinaison : plateforme PHP/Laravel

Vérification du **12 décembre 2026** contre les sources officielles des éditeurs (pages de versions supportées, notes de version, registres de paquets). Une brique non revérifiée l'indique explicitement. Les outils de développement et de pipeline (formatage, analyse statique, tests, supply chain, charge) suivent la règle « dernière version publiée ».

| Fonction | Outil retenu | Version minimale de sécurité | État du support (source officielle) |
|---|---|---|---|
| Langage | PHP | **8.4** pour tout nouveau projet ; 8.3 admis pour un projet existant, avec plan de migration daté | 8.4 : correctifs jusqu'au 31/12/2026, sécurité jusqu'au 31/12/2028 ; 8.3 : sécurité seule, fin le 31/12/2027 ; 8.2 : fin le 31/12/2026, proscrit (php.net, versions supportées) |
| Framework | Laravel | **13.x**, dernière version corrective ; Laravel 12 uniquement avec migration achevée avant le 24/02/2027 | 13 : publié le 17/03/2026, sécurité jusqu'au 1er trimestre 2028 ; 12 : sécurité jusqu'au 24/02/2027 (laravel.com, politique de support) |
| Interface réactive | Livewire | **4.4.12** (branche 4) | 4.4.12 publiée le 07/12/2026 ; la branche 3 reçoit encore des correctifs (3.8.14 le même jour), à quitter pour la branche 4 (packagist) |
| Base de données | PostgreSQL (scram-sha-256 exclusivement) | **16.16** (ou branche majeure plus récente, à sa dernière version mineure) | 16.16 publiée le 12/11/2026 avec des correctifs de sécurité ; branche 16 supportée jusqu'au 09/11/2028 ; branche 14 en fin de vie depuis le 12/11/2026 (postgresql.org, politique de versions) |
| Cache / files / bus | **Valkey** (BSD-3-Clause) | **9.x**, dernière version corrective ; 8.1.x admis | Valkey 9.2 disponible depuis le 20/11/2026 ; 8.1.9 et 7.2.14 maintenues au 21/07/2026 (valkey.io). Redis 7.2 n'est plus une cible : fin de vie annoncée par l'éditeur au 28/02/2026 |
| Formatage / analyse statique | Pint / PHPStan + Larastan (niveau max) | Dernière version publiée | Outils de développement, hors exposition |
| Tests / architecture | Pest + PHPUnit / Deptrac | Dernière version publiée | Outils de développement, hors exposition |
| RBAC / MFA / audit | spatie/laravel-permission / pragmarx/google2fa / owen-it/laravel-auditing | **8.6.1** / **9.1.0** / **14.0.7** | Publiées respectivement le 09/12/2026, le 15/08/2026 et le 28/10/2026 ; à recontrôler par `composer audit` à chaque build (packagist) |
| Exports | PhpWord / maatwebsite-excel / dompdf | **1.4.0** / **4.0.7** / **3.1.6** | Publiées respectivement le 05/06/2025, le 17/11/2026 et le 20/07/2026 ; PhpWord sans nouvelle version depuis juin 2025, santé du projet à surveiller (§7) (packagist) |
| Antivirus uploads | ClamAV (définitions quotidiennes) | **1.5.5**, ou **1.4.7** sur la branche LTS | Correctifs de sécurité 1.5.5 et 1.4.7 publiés le 18/11/2026 ; branche 1.3 en fin de vie depuis le 07/02/2026 (clamav.net) |
| Bordure | NGINX (TLS 1.3, CSP à nonce, HSTS) | **1.30.9** (branche stable 1.30) | 1.30.9 publiée le 09/12/2026 avec six correctifs de sécurité (nginx.org) |
| Supervision | Uptime Kuma + Sentry [tous niveaux] ; + SigNoz [C2+] ; + Wazuh [C3] | Uptime Kuma **2.5.12** (branche 2 ; la 3.0 est en bêta, hors production) ; SigNoz **0.153.0** ; Wazuh **4.14.11** ; Sentry auto-hébergé **26.11.0** au minimum | Uptime Kuma 2.5.12 (18/11/2026, correctif de sécurité), SigNoz 0.153.0 (02/12/2026), Wazuh 4.14.11 (25/11/2026) — sources éditeurs ; Sentry auto-hébergé 26.11.0 publiée le 18/11/2026 : passage à ClickHouse 26.8 pour corriger CVE-2026-116366 (exécution de code à distance sans authentification), processeur x86 avec AVX2 requis, mise à jour de `SENTRY_TSDB` dans `sentry.conf.py` avant migration (getsentry/self-hosted, notes de version) |
| Supply chain | composer audit + npm audit, Trivy, Syft, cosign | Dernière version publiée | Outils de pipeline |
| Secrets | SOPS + age ou secrets de la plateforme CI [C1] ; OpenBao [C2+] | SOPS **3.13.3** ; OpenBao **2.7.x**, dernière version corrective (2.7.2 au minimum) ; age **1.4.0**, clés post-quantiques exclusivement | OpenBao ne maintient que la dernière branche ; 2.7.2 publiée le 26/10/2026 (openbao.org) ; SOPS 3.13.3 publiée le 23/07/2026, embarque la bibliothèque age 1.3.1 qui accepte les destinataires post-quantiques (getsops/sops, `go.mod`) ; age 1.4.0 publiée le 01/12/2026 : `age-keygen` génère par défaut des clés post-quantiques, les clés X25519 historiques sont signalées comme obsolètes et les fichiers chiffrés avec elles doivent être rechiffrés avec une clé post-quantique (FiloSottile/age, notes de version) |
| Charge | k6 (usage interne — AGPL sans incidence) | Dernière version publiée | Outil interne |
| Orchestration | Docker Compose sur hôte unique [C1] ; production et pré-production séparées [C2] ; Kubernetes en haute disponibilité (référence), durci CIS, PgBouncer [C3] | Docker Engine **29.10.1** ; Kubernetes **1.36** ou **1.37** | Docker Engine 29.10.1 publié le 24/11/2026 (docs.docker.com) ; Kubernetes 1.35 entre en maintenance le 28/12/2026, fin de vie le 28/02/2027 (kubernetes.io) |

### Règle de version minimale de sécurité

- Une brique exposée ou structurante utilise une **branche maintenue par son éditeur**, au **niveau de correctifs validé contre les avis de sécurité applicables** à sa configuration (modules activés, fonctionnalités exposées). Un numéro de version figé dans ce tableau est un point de repère daté, jamais une garantie : il est dépassé dès le correctif suivant.
- Chaque projet consigne dans son `/docs/toolchain.md`, pour chaque brique exposée : la **version exacte déployée**, sa **source** (dépôt officiel, registre d'images), la **date de vérification** contre les avis de sécurité et, pour une image de conteneur, son **empreinte** (digest).
- **Revue trimestrielle** de ce tableau, et **revue intermédiaire** à chaque avis de sécurité affectant une brique listée, dans les délais de `06-securite-developpeur.md` §4 ; chaque revue est datée dans `CHANGELOG.md`. Revue du **12 décembre 2026** : toutes les briques du tableau vérifiées contre les sources officielles de leurs éditeurs (pages de versions supportées, notes de version, registre packagist) ; prochaine revue trimestrielle au plus tard en mars 2027.
- Une version minimale ne désigne jamais une branche dont l'éditeur a cessé la maintenance : la branche 1.25 de NGINX, citée jusqu'à la v1.2.1, n'est plus maintenue.
- Le contrôleur **ingress-nginx** (contrôleur communautaire Kubernetes) : projet retiré par Kubernetes en mars 2026, plus aucun correctif de sécurité — proscrit ; utiliser le contrôleur NGINX maintenu par F5 ou une implémentation de Gateway API.

## 5. Licences — vigilances connues

- **Redis** : licences RSALv2/SSPLv1 à partir de 7.4, puis une licence libre différente à partir de la branche 8 ; la branche 7.2 n'est plus une cible de sécurité. Retenir **Valkey** (BSD-3-Clause, protocole compatible).
- **HashiCorp Vault** : licence BUSL — préférer **OpenBao** (MPL-2.0, fork compatible).
- **k6** : AGPL-3.0 — admis en outil interne uniquement, jamais intégré au produit livré (replis : Gatling, Locust).
- Tout outil absent de l'inventaire du projet doit être **validé par la direction technique avant usage**.

## 6. Critères d'acceptation d'un outil

Tout nouvel outil (bibliothèque structurante, service, SaaS, agent) est évalué contre les critères suivants **avant adoption**, évaluation consignée dans le `/docs/toolchain.md` du projet — un outil adopté sans évaluation se découvre en incident ou en audit :

| Critère | Question à trancher |
|---|---|
| **Licence** | Compatible avec l'usage (interne vs intégré au livrable) ? Risque de changement de licence (précédents Redis, Vault, §5) ? |
| **Souveraineté** | Où tournent le service et ses données ? Sous quelle juridiction ? Compatible avec les exigences du client et du cadre légal local ? |
| **Données traitées** | Quelles données transitent par l'outil (code, secrets, données personnelles, données client) ? Un outil qui voit les données entre au registre des traitements (`15-gouvernance-des-donnees.md`). |
| **Santé du mainteneur** | Projet actif (commits, releases, réponse aux vulnérabilités) ? Un seul mainteneur est un point de défaillance unique. |
| **Cadence de patch** | Les vulnérabilités sont-elles corrigées rapidement ? Historique CVE vérifié. |
| **Plan de sortie** | Comment sort-on de l'outil (format d'export, alternative identifiée, coût de migration estimé) ? Un outil sans porte de sortie est un engagement irréversible pris par défaut. |

- Un critère non satisfaisant n'interdit pas l'adoption mais exige une **décision explicite de la direction technique**, tracée avec le risque accepté.

## 7. OpenSSF Scorecard pour les dépendances critiques [SHOULD]

- Les dépendances open source **critiques** (exposées au réseau, touchant l'authentification/crypto, ou sans remplacement rapide) sont évaluées avec **OpenSSF Scorecard ou équivalent** avant adoption puis au moins annuellement — le score objective la santé du projet au lieu de s'en remettre à sa notoriété.
- Un score en dégradation nette ou un signal grave (dépôt archivé, mainteneur parti, revues absentes) déclenche l'examen du plan de sortie (§6) ; le résultat de l'évaluation est consigné dans le `/docs/toolchain.md`.

## 8. Souveraineté : alternatives self-hosted

- Quand un SaaS est **incompatible avec les exigences de souveraineté** du projet (localisation des données, juridiction, client secteur public), l'équivalent **auto-hébergé prime** — la commodité d'un SaaS ne prévaut jamais sur une exigence de souveraineté contractuelle ou légale.
- Replis canoniques déjà admis par ce corpus : Sentry auto-hébergé, SigNoz, Uptime Kuma, Wazuh, OpenBao, SonarQube ; toute fonction de la table §2 doit avoir un repli auto-hébergeable identifié dans le `/docs/toolchain.md` du projet.
- Le choix SaaS vs self-hosted est un choix d'architecture : il se trace en ADR avec les données traitées (§6) et le coût d'exploitation honnêtement estimé (`08-exploitation-observabilite.md` §8).
