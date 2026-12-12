#!/usr/bin/env python3
"""Génère Standards-Developpement-ACS-Groupe.docx depuis les sources Markdown du dépôt.

Usage : python3 scripts/gen-docx.py   (depuis la racine du dépôt ; nécessite pandoc)
Le document est généré : il ne se modifie jamais à la main. Les styles viennent de
scripts/gabarit-reference.docx.
"""
import hashlib, re, subprocess, sys, tempfile
from datetime import date
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / 'Standards-Developpement-ACS-Groupe.docx'
GABARIT = RACINE / 'scripts' / 'gabarit-reference.docx'

SOURCES = (['README.md'] + sorted(p.name for p in RACINE.glob('[0-1][0-9]-*.md'))
           + ['MATRICE-ADOPTION.md', 'GUIDE-MIGRATION-V2.md', 'CHANGELOG.md'])

SAUT = '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'

def version_courante():
    # Première ligne « ## vX.Y.Z — date » du changelog, découpée sans expression régulière.
    for ligne in (RACINE / 'CHANGELOG.md').read_text(encoding='utf-8').splitlines():
        if ligne.startswith('## v') and ' — ' in ligne:
            version, _, date_version = ligne[4:].partition(' — ')
            return version.strip(), date_version.strip()
    sys.exit('Version introuvable dans CHANGELOG.md')

def mettre_a_jour_champs_a_l_ouverture():
    """Demande à Word de calculer le sommaire à l'ouverture (w:updateFields) et corrige
    les écarts de pandoc au schéma OOXML."""
    import shutil, zipfile
    tmp = SORTIE.with_suffix('.tmp')
    with zipfile.ZipFile(SORTIE) as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == 'word/settings.xml':
                # Les réglages du gabarit sont repris tels quels (pandoc en altère l'ordre, ce que le
                # schéma OOXML refuse), puis complétés par updateFields.
                with zipfile.ZipFile(GABARIT) as zg:
                    data = zg.read('word/settings.xml')
                # Ordre imposé par le schéma : updateFields précède footnotePr (ou se place en fin).
                if b'<w:footnotePr' in data:
                    data = data.replace(b'<w:footnotePr', b'<w:updateFields w:val="true"/><w:footnotePr', 1)
                else:
                    data = data.replace(b'</w:settings>', b'<w:updateFields w:val="true"/></w:settings>', 1)
            elif item.filename == 'word/document.xml':
                # Schéma OOXML : dans tblPr, jc précède tblLook (pandoc les inverse).
                data = re.sub(rb'(<w:tblLook [^>]*/>)(<w:jc [^>]*/>)', rb'\2\1', data)
            elif item.filename == 'word/numbering.xml':
                # Schéma OOXML : nsid sur 8 chiffres hexadécimaux.
                data = re.sub(rb'(<w:nsid w:val=")([0-9A-Fa-f]{1,7})(")',
                              lambda m: m.group(1) + m.group(2).rjust(8, b'0') + m.group(3), data)
            zout.writestr(item, data)
    shutil.move(tmp, SORTIE)

def main():
    version, date_version = version_courante()
    textes = [(RACINE / f).read_text(encoding='utf-8') for f in SOURCES]
    # Les badges d'intégration continue n'ont pas de sens dans un document imprimable.
    textes_doc = [re.sub(r'^\[!\[.*$\n?', '', t, flags=re.M) for t in textes]
    empreinte = hashlib.sha256(''.join(textes).encode('utf-8')).hexdigest()[:16]
    controle = f"""# Contrôle documentaire

| | |
|---|---|
| Version | {version} — {date_version} |
| Date de génération | {date.today().strftime('%d/%m/%Y')} |
| Source | Dépôt Markdown standards-acs-groupe — ce document est généré par `scripts/gen-docx.py`, ne pas le modifier manuellement |
| Documents inclus | {len(SOURCES)} : {', '.join(SOURCES)} |
| Empreinte des sources (SHA-256, tronquée) | {empreinte} |
| Approbateur | [Responsable technique ACS Groupe — visa à apposer] |

| Version | Date | Nature |
|---|---|---|
| 1.0 | 10/07/2026 | Corpus initial (11 documents) |
| 1.1 | 10/07/2026 | +5 documents, matrice d'adoption, MUST/SHOULD |
| 1.2 | 10/07/2026 | Auditable international : registre de contrôles ACS-*, mapping référentiels, docs 16-19, standard vivant |
| 1.2.1 | 11/07/2026 | Parcours d'onboarding auto-rythmé (terminologie) |
| 2.0.0 | 12/12/2026 | Exigences proportionnées au niveau de criticité (C1, C2, C3) et au profil de plateforme ; document 00 ; guide de migration |
"""
    corps = controle + SAUT + SAUT.join(textes_doc)
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as f:
        f.write(corps)
        source = f.name
    subprocess.run([
        'pandoc', source, '-f', 'gfm+raw_attribute', '-o', str(SORTIE),
        f'--reference-doc={GABARIT}', '--toc', '--toc-depth=1',
        '-M', 'toc-title=Sommaire', '-M', f'title=Standards de développement ACS Groupe — v{version}',
    ], check=True)
    mettre_a_jour_champs_a_l_ouverture()
    print(f'{SORTIE.name} généré : v{version}, {len(SOURCES)} documents, empreinte {empreinte}')

if __name__ == '__main__':
    main()
