"""Convertit les modèles OPUS-MT pour CTranslate2 et écrit les zips et models.json.

Outil de développement : pip install ctranslate2 transformers sentencepiece torch sacremoses
Usage : python tools/build_models.py <dossier de travail>
"""
import hashlib, json, os, re, shutil, subprocess, sys, urllib.request, zipfile

# paire -> (modèle Helsinki-NLP, licence, jetons de langue {"": défaut, variante: jeton})
MODELS = {
    'ja-en': ('opus-mt-ja-en', 'apache-2.0', {}),
    'en-ar': ('opus-mt-en-ar', 'apache-2.0', {'': '>>ara<<'}),
    'en-da': ('opus-mt-en-da', 'apache-2.0', {}),
    'en-de': ('opus-mt-en-de', 'cc-by-4.0', {}),
    'en-es': ('opus-mt-en-es', 'apache-2.0', {}),
    'en-fi': ('opus-mt-en-fi', 'apache-2.0', {}),
    'en-fr': ('opus-mt-en-fr', 'apache-2.0', {}),
    'en-it': ('opus-mt-en-it', 'apache-2.0', {}),
    'en-nl': ('opus-mt-en-nl', 'apache-2.0', {}),
    'en-pt': ('opus-mt-tc-big-en-pt', 'cc-by-4.0', {'': '>>por<<', 'BR': '>>pob<<'}),
    'en-ru': ('opus-mt-en-ru', 'apache-2.0', {}),
    'en-sv': ('opus-mt-en-sv', 'apache-2.0', {}),
    'en-tr': ('opus-mt-tc-big-en-tr', 'cc-by-4.0', {}),
    'en-zh': ('opus-mt-en-zh', 'apache-2.0', {'': '>>cmn_Hans<<', 'Hant': '>>cmn_Hant<<'}),
}
LICENSES = {
    'apache-2.0': ('https://www.apache.org/licenses/LICENSE-2.0.txt', 'Apache License 2.0'),
    'cc-by-4.0': ('https://creativecommons.org/licenses/by/4.0/legalcode.txt', 'CC BY 4.0'),
}

def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()

def main(work):
    from huggingface_hub import hf_hub_download
    out, dist = os.path.join(work, 'out'), os.path.join(work, 'dist')
    os.makedirs(dist, exist_ok=True)
    index = {}
    for pair, (name, lic, prefixes) in MODELS.items():
        d = os.path.join(out, pair)
        repo = 'Helsinki-NLP/' + name
        subprocess.run(['ct2-transformers-converter', '--model', repo, '--output_dir', d,
                        '--quantization', 'int8', '--force'], check=True)
        for f in ('source.spm', 'target.spm', 'README.md'):
            shutil.copy(hf_hub_download(repo, f), os.path.join(d, 'MODEL_CARD.md' if f == 'README.md' else f))
        for variant, token in prefixes.items():
            open(os.path.join(d, 'prefix.txt' if not variant else f'prefix-{variant}.txt'), 'w').write(token + '\n')
        url, title = LICENSES[lic]
        open(os.path.join(d, 'LICENSE.txt'), 'wb').write(fetch(url))
        open(os.path.join(d, 'NOTICE.txt'), 'w', encoding='utf-8').write(
            f"Modèle de traduction {pair} pour Crowbar / translation model {pair} for Crowbar\n\n"
            f"Origine / source : {repo} (https://huggingface.co/{repo}),\n"
            "Language Technology Research Group, Université d'Helsinki (OPUS-MT, Jörg Tiedemann et al.).\n"
            f"Licence : {title} (texte dans LICENSE.txt).\n\n"
            "Modifications : converti au format CTranslate2 avec ct2-transformers-converter, poids\n"
            "quantifiés en int8. Les fichiers source.spm et target.spm sont repris tels quels.\n"
            "Changes: converted to CTranslate2 format with ct2-transformers-converter, int8 quantization.\n"
            "source.spm and target.spm are unchanged.\n\nFiche d'origine du modèle : MODEL_CARD.md.\n")
        z = os.path.join(dist, pair + '.zip')
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_STORED) as f:
            for n in sorted(os.listdir(d)):
                f.write(os.path.join(d, n), pair + '/' + n)
        index[pair] = {'file': pair + '.zip', 'size': os.path.getsize(z),
                       'sha256': hashlib.sha256(open(z, 'rb').read()).hexdigest(),
                       'license': lic, 'source': repo}
    json.dump({'format': 1, 'models': index}, open(os.path.join(dist, 'models.json'), 'w'), indent=2)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'work')
