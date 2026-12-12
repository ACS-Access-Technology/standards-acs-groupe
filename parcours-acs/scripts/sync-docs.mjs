// Copie dans public/docs/ les seuls documents publiés par le parcours (liste explicite),
// et supprime toute copie qui n'y figure plus. Les fichiers de travail du dépôt
// (consignes d'outillage, revues internes, directives d'implémentation) ne sont jamais publiés.
import { copyFileSync, mkdirSync, readdirSync, rmSync, existsSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const racine = join(dirname(fileURLToPath(import.meta.url)), '..', '..')
const cible = join(dirname(fileURLToPath(import.meta.url)), '..', 'public', 'docs')

const CORPUS = [
  '00-classification-plateformes.md', '01-onboarding-developpeur.md', '02-standards-de-code.md',
  '03-workflow-git-revues.md', '04-regles-architecture.md', '05-strategie-tests.md',
  '06-securite-developpeur.md', '07-cicd-supply-chain.md', '08-exploitation-observabilite.md',
  '09-toolchain.md', '10-gabarits.md', '11-conception-api.md', '12-cycle-de-vie-projet.md',
  '13-vie-du-produit-mco.md', '14-auto-audit.md', '15-gouvernance-des-donnees.md',
  '16-cartographie-controles-internationaux.md', '17-registre-risques-derogations.md',
  '18-platform-engineering.md', '19-gouvernance-ia-et-agents.md',
]
const ANNEXES = [
  'README.md', 'CHANGELOG.md', 'LEXIQUE.md', 'MATRICE-ADOPTION.md', 'GUIDE-MIGRATION-V2.md',
  'PROPOSITIONS-ENRICHISSEMENT-AUDIT-INTERNATIONAL.md',
]
const PUBLIES = [...CORPUS, ...ANNEXES]

mkdirSync(cible, { recursive: true })
let copies = 0
for (const f of PUBLIES) {
  const source = join(racine, f)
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
