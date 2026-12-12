# Guide de migration — passage à la v2.0 du standard

> Ce guide s'adresse aux projets ouverts sous la v1.x. La migration se fait **à la prochaine porte** du projet (`12-cycle-de-vie-projet.md`) ; elle ne justifie ni arrêt de projet ni refonte d'infrastructure en cours d'incrément.

## 1. Ce qui change pour un projet existant

- La v1.x appliquait toutes les règles à toutes les plateformes. La v2.0 les applique **selon le niveau de criticité (C1, C2, C3) et le profil** de la plateforme (`00-classification-plateformes.md`).
- Pour une plateforme **C3**, aucune exigence n'est retirée, et certaines sont renforcées : contrôleur d'admission pour la policy-as-code (`07` §1 bis, auparavant [SHOULD]), haute disponibilité précisée (plan de contrôle à trois membres, deux domaines de panne au moins, stockage répliqué, point d'entrée redondant — `07` §5), MAS-L2 + MAS-R pour une application mobile (`06` §1), séparation entre CI et production (`07` §1 bis).
- Pour une plateforme **C1 ou C2**, des exigences deviennent non applicables (site de reprise, Kubernetes, quatre environnements, write-ahead généralisé…). Les dérogations ouvertes sous la v1.x sur ces exigences sont **closes** : elles deviennent `non applicable (niveau)`.

## 2. Étapes, dans l'ordre

1. **Classer la plateforme** avec la grille de `00-classification-plateformes.md` §3 ; consigner le résultat dans `/docs/classification.md` (gabarit §8) ; le faire approuver par le sponsor.
2. **Vérifier la capacité** : l'équipe minimale du niveau (§6) est-elle disponible ? Si non, inscrire le risque au registre avec un plan daté.
3. **Mettre à jour la matrice d'adoption** au format v2.0, en **reportant d'abord** les statuts, preuves, liens et responsables existants dans le nouveau modèle — la copie du nouveau modèle ne remplace jamais la matrice du projet sans ce report : ajouter la ligne `ACS-PRJ-001`, la colonne Niveaux, et requalifier chaque contrôle — `non applicable (niveau)`, `non applicable (profil)`, ou statut de conformité au seuil du niveau.
4. **Revoir le registre des dérogations** (`17-registre-risques-derogations.md`) :
   - dérogation portant sur une exigence désormais hors niveau ou hors profil : statut `résorbée`, motif « non applicable en v2.0 », date ;
   - dérogation temporaire de moins de 30 jours sur un [MUST] : peut être convertie en écart léger, **sauf** si elle porte sur un invariant ou sur une exclusion de l'écart léger (autorisation, secrets, isolation, audit) — elle reste alors une dérogation ADR ;
   - toute autre dérogation : inchangée.
5. **Contrôler les nouvelles exigences applicables à tous** :
   - jobs de construction et de test **hors de l'hôte de production** (runner managé ou hôte de CI dédié) — ou, en C1 seulement, maintenus sur l'hôte de production par une ADR approuvée démontrant l'isolation (`07-cicd-supply-chain.md` §1 bis) — sans accès au socket Docker, aux volumes, aux identifiants ni au réseau d'administration de la production ; déploiement en job distinct, seul destinataire des secrets de production ; runners auto-hébergés éphémères et limités aux dépôts privés (`07-cicd-supply-chain.md` §1 bis) ;
   - secrets hors du code (invariant), y compris pour les plateformes C1 ;
   - copie des sauvegardes hors de l'hôte de production, et alerte sur tout échec de sauvegarde planifiée (`08` §4) ;
   - pour les projets dont la bordure est NGINX (une implémentation de Gateway API est admise en C3, `07` §5) : NGINX en branche stable maintenue, au dernier niveau de correctifs, version exacte, source, date de vérification et empreinte consignées dans `/docs/toolchain.md` (`09-toolchain.md` §4) ; aucun contrôleur ingress-nginx communautaire ;
   - pour une plateforme C3 : contrôleur d'admission en place, haute disponibilité conforme à `07` §5 ;
   - écarts légers en cours requalifiés selon les cinq éléments obligatoires et les exclusions (`17-registre-risques-derogations.md` §3).
6. **Mettre à jour le dépôt** : remplacer `/docs/matrice-adoption.md` par la version reportée à l'étape 3, ajouter `/docs/classification.md`, mettre à jour la copie locale du skill `acs-dev-guard` (il lit désormais le niveau du projet).

## 3. Preuve de migration

À la porte où la migration est faite, l'evidence log du projet contient : `/docs/classification.md` approuvé, la matrice au format v2.0 revalidée, et le registre des dérogations mis à jour avec ses clôtures motivées.
