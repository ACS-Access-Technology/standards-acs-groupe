// Copie dans public/docs/ les seuls documents publiés par le parcours (liste explicite),
// et supprime toute copie qui n'y figure plus. Les fichiers de travail du dépôt
// (consignes d'outillage, revues internes, directives d'implémentation) ne sont jamais publiés.
import { copyFileSync, mkdirSync, readdirSync, rmSync, existsSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const racine = join(dirname(fileURLToPath(import.meta.url)), '..', '..')
const cible = join(dirname(fileURLToPath(import.meta.url)), '..', 'public', 'docs')

// Les 20 documents numérotés du corpus (00 à 19), nommés comme dans scripts/sync-references.mjs.
const NOMS = {
  '00': 'classification-plateformes', '01': 'onboarding-developpeur', '02': 'standards-de-code',
  '03': 'workflow-git-revues', '04': 'regles-architecture', '05': 'strategie-tests',
  '06': 'securite-developpeur', '07': 'cicd-supply-chain', '08': 'exploitation-observabilite',
  '09': 'toolchain', '10': 'gabarits', '11': 'conception-api', '12': 'cycle-de-vie-projet',
  '13': 'vie-du-produit-mco', '14': 'auto-audit', '15': 'gouvernance-des-donnees',
  '16': 'cartographie-controles-internationaux', '17': 'registre-risques-derogations',
  '18': 'platform-engineering', '19': 'gouvernance-ia-et-agents',
}
const CORPUS = Object.entries(NOMS).map(([n, nom]) => `${n}-${nom}.md`)
const ANNEXES = [
  'README.md', 'CHANGELOG.md', 'LEXIQUE.md', 'MATRICE-ADOPTION.md', 'GUIDE-MIGRATION-V2.md',
  'PROPOSITIONS-ENRICHISSEMENT-AUDIT-INTERNATIONAL.md',
]
// Décisions sur le standard lui-même, publiées pour que le changelog reste vérifiable depuis le site.
const DECISIONS = ['docs/adr/ADR-001-standard-v2-proportionnalite.md']
const PUBLIES = [...CORPUS, ...ANNEXES, ...DECISIONS.map(d => d.split('/').pop())]

mkdirSync(cible, { recursive: true })
let copies = 0
for (const chemin of [...CORPUS, ...ANNEXES, ...DECISIONS]) {
  const f = chemin.split('/').pop()
  const source = join(racine, chemin)
  if (!existsSync(source)) {
    console.error(`❌ document publié introuvable : ${f}`)
    process.exit(1)
  }
  copyFileSync(source, join(cible, f))
  copies++
}
let retires = 0
for (const f of readdirSync(cible)) {
  if (f.endsWith('.md') && !PUBLIES.includes(f)) {
    rmSync(join(cible, f))
    retires++
  }
}
console.log(`sync-docs : ${copies} documents publiés dans public/docs/, ${retires} copie(s) non publiée(s) retirée(s)`)
