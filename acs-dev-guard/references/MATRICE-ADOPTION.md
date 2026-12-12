# Matrice d'adoption du standard — outil d'audit par projet

> À copier dans le dépôt du projet (`/docs/matrice-adoption.md`), remplie à J3 (fondations) puis **revalidée à chaque porte**. C'est l'outil de collecte des preuves : un contrôle sans preuve datée n'est pas conforme. Le détail de chaque contrôle (exigence complète, seuil, référentiels) est dans `16-cartographie-controles-internationaux.md`.

**Projet** : ……… **Responsable technique** : ……… **Date** : ……… **Porte** : J…

**Niveau de criticité** : C… **Profils** : P-… (source : `/docs/classification.md`, `00-classification-plateformes.md`)

**Statuts autorisés** : `conforme` · `partiel` · `non conforme` · `non applicable (niveau)` · `non applicable (profil)` · `non applicable` (autre motif, justifié) · `écart léger` (cinq éléments obligatoires et exclusions : `17-registre-risques-derogations.md` §3) · `dérogation ADR` (lien vers l'ADR + date de résorption — reportée dans `17-registre-risques-derogations.md`).

**Colonne Niveaux** : niveaux auxquels le contrôle s'applique (`Tous`, `C2+`, `C3`) ; une mention entre parenthèses signale un seuil gradué par niveau (`00-classification-plateformes.md` §5).

**Règle de passage de porte** : tout [MUST] applicable au niveau et au profil, en `non conforme` ou `partiel` sans dérogation ADR approuvée ni écart léger en cours de validité = critère de non-passage. Un écart sur un **invariant** ou sur une exclusion de l'écart léger (autorisation, secrets, isolation, audit) ne passe la porte qu'avec une **dérogation ADR approuvée**. De même, quand un **reclassement vers le haut est constaté à la porte en cours**, chaque contrôle du nouveau niveau non tenu exige une dérogation ADR approuvée ; l'écart léger n'est pas admis (`00-classification-plateformes.md` §3).

## Projet

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-PRJ-001 | Classification niveau + profils, revalidée à chaque porte | Tous | | | | | |

## Socle et accès

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-SOC-001 | MFA sur tous les comptes | Tous | | | | | |
| ACS-SOC-002 | Aucun accès dev en écriture en prod | Tous | | | | | |
| ACS-SOC-003 | Offboarding : révocation ≤ 24 h + rotation | Tous | | | | | |

## Code et Git

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-COD-001 | Analyse statique max, zéro erreur | Tous | | | | | |
| ACS-COD-002 | Code IA relu et testé comme code humain | Tous | | | | | |
| ACS-GIT-001 | `main` protégée sans exception | Tous | | | | | |
| ACS-GIT-002 | Scan de secrets pre-commit + CI | Tous | | | | | |
| ACS-GIT-003 | Revue sécurité bloquante sur zones sensibles | Tous | | | | | |

## Architecture et API

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-ARC-001 | Tests d'architecture bloquants en CI | Tous | | | | | |
| ACS-ARC-002 | Outbox dès qu'il y a événements, schémas versionnés | Tous (si événements) | | | | | |
| ACS-ARC-003 | Migrations expand/contract testées | Tous | | | | | |
| ACS-ARC-004 | Audit append-only ; write-ahead + WORM en C2+ | Tous (gradué) | | | | | |
| ACS-ARC-005 | Défense en profondeur (niveau base en C3 / multi-tenant) | Tous (gradué) | | | | | |
| ACS-API-001 | Policies deny-by-default + tests deux sens | Tous | | | | | |
| ACS-API-002 | RFC 9457, pagination, idempotence | Tous | | | | | |

## Tests et qualité

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-TST-001 | Suite sécurité bloquante (IDOR, RBAC, CSP, MFA) | Tous | | | | | |
| ACS-TST-002 | Couverture ≥ objectif + quality-gate | Tous | | | | | |
| ACS-TST-003 | Flaky réparé/supprimé ≤ 7 jours | Tous | | | | | |
| ACS-TST-004 | Jalon de charge bloquant avant prod | C2+ ; tout niveau si module critique | | | | | |

## Sécurité et supply chain

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-SEC-001 | SLA correctifs 72 h / 7 j / 30 j | Tous | | | | | |
| ACS-SEC-002 | Exposition CVE répondue < 1 h via SBOM | Tous | | | | | |
| ACS-SEC-003 | Threat models versionnés par feature majeure | Tous (gradué) | | | | | |
| ACS-SEC-004 | Argon2id/bcrypt, crypto agility | Tous | | | | | |
| ACS-CHN-001 | Processus dépendance complet + quarantaine | Tous | | | | | |
| ACS-CHN-002 | SBOM par build, archivé | Tous | | | | | |
| ACS-CHN-003 | SHA-pinning + artefacts signés vérifiés | Tous | | | | | |

## CI/CD et exploitation

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-CIC-001 | Pipeline 8 étapes bloquantes | Tous (gradué) | | | | | |
| ACS-CIC-002 | IaC exclusive, drift nul | Tous | | | | | |
| ACS-CIC-003 | Rollback testé à chaque release majeure | Tous | | | | | |
| ACS-EXP-001 | Restauration réelle : intervalle max. 30 j (C2+), 120 j (C1) | Tous (gradué) | | | | | |
| ACS-EXP-002 | Supervision hors prod, alerting testé | Tous (gradué) | | | | | |
| ACS-EXP-003 | 100 % des alertes avec runbook | Tous | | | | | |
| ACS-EXP-004 | Budget d'erreur appliqué | C2+ | | | | | |
| ACS-EXP-005 | Postmortems ≤ 5 j, actions suivies | Tous | | | | | |

## Données, MCO, IA

| Contrôle | Exigence (résumé) | Niveaux | Statut | Preuve | Lien preuve | Responsable | Prochaine revue |
|---|---|---|---|---|---|---|---|
| ACS-DON-001 | Schéma 100 % classé | Tous | | | | | |
| ACS-DON-002 | Purges de rétention en code, testées | Tous | | | | | |
| ACS-DON-003 | Anonymisation hors prod testée | Tous | | | | | |
| ACS-DON-004 | Droits des personnes outillés | Tous | | | | | |
| ACS-MCO-001 | Inventaire EOL, plans < 6 mois | Tous | | | | | |
| ACS-MCO-002 | Export de réversibilité testé < 12 mois | Tous | | | | | |
| ACS-IA-001 | Écritures sensibles IA confirmées par un humain | Tous | | | | | |
| ACS-IA-002 | Descriptions MCP versionnées et revues | Tous | | | | | |

## Prérequis de fondations (à J3, en plus des contrôles)

- [ ] `/docs/toolchain.md` produit (gabarit `10-gabarits.md` §7)
- [ ] `/docs/classification.md` approuvé (niveau et profils)
- [ ] Environnements du niveau en place (`07-cicd-supply-chain.md` §3) : C1 développement + production + environnement éphémère de CI ; C2 + pré-production en données anonymisées exclusivement ; C3 + site de reprise
- [ ] Hébergement conforme au niveau (`07-cicd-supply-chain.md` §5)
- [ ] Jobs de construction et de test hors de l'hôte de production ; déploiement en job distinct, seul destinataire des secrets de production (`07-cicd-supply-chain.md` §1 bis)
- [ ] Secrets injectés à l'exécution selon le niveau (C1 : secrets CI ou SOPS ; C2+ : coffre-fort) ; zéro secret versionné en clair
- [ ] Feature flags opérationnels
- [ ] Critères d'acceptation Given/When/Then exigés à la Definition of Ready

## Écarts légers actifs (≤ 30 jours)

| Contrôle | Évaluation du risque | Mesure compensatoire | Propriétaire | Échéance (≤ 30 j) | Approbateur |
|---|---|---|---|---|---|
| | | | | | |

## Dérogations actives

| Contrôle dérogé | ADR | Contrôle compensatoire | Date de résorption | Approbateur |
|---|---|---|---|---|
| | | | | |

*Une dérogation sans ADR approuvée, sans compensatoire et sans date de résorption n'est pas une dérogation : c'est une non-conformité. Le registre complet vit dans `17-registre-risques-derogations.md`.*
