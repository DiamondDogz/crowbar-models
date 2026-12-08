# crowbar-models

Modèles de traduction hors ligne que Crowbar télécharge quand un joueur active **Paramètres ›
Trophées › Traduire les trophées absents de ma langue**. La traduction se fait sur le PC du
joueur ; rien n'est envoyé. Crowbar ne prend que les modèles de la langue du joueur.

Les modèles sont dans les [Releases](https://github.com/DiamondDogz/crowbar-models/releases)
(un zip par paire de langues), décrits par [`models.json`](models.json) : taille, empreinte
SHA-256, licence et origine de chacun.

## Origine et licences

Tous viennent du projet **OPUS-MT** du Language Technology Research Group de l'université
d'Helsinki (Jörg Tiedemann et al.), publiés sur Hugging Face sous `Helsinki-NLP/…` :

| Paire | Modèle d'origine | Licence |
|---|---|---|
| ja-en | opus-mt-ja-en | Apache-2.0 |
| en-ar | opus-mt-en-ar | Apache-2.0 |
| en-da | opus-mt-en-da | Apache-2.0 |
| en-de | opus-mt-en-de | CC BY 4.0 |
| en-es | opus-mt-en-es | Apache-2.0 |
| en-fi | opus-mt-en-fi | Apache-2.0 |
| en-fr | opus-mt-en-fr | Apache-2.0 |
| en-it | opus-mt-en-it | Apache-2.0 |
| en-nl | opus-mt-en-nl | Apache-2.0 |
| en-pt | opus-mt-tc-big-en-pt | CC BY 4.0 |
| en-ru | opus-mt-en-ru | Apache-2.0 |
| en-sv | opus-mt-en-sv | Apache-2.0 |
| en-tr | opus-mt-tc-big-en-tr | CC BY 4.0 |
| en-zh | opus-mt-en-zh | Apache-2.0 |

**Modifications** : chaque modèle est converti au format CTranslate2
(`ct2-transformers-converter`, poids quantifiés en int8). Les fichiers `source.spm` et
`target.spm` sont repris tels quels. Chaque zip contient le texte de sa licence
(`LICENSE.txt`), ces mentions (`NOTICE.txt`) et la fiche d'origine (`MODEL_CARD.md`).

`prefix.txt` (et `prefix-<variante>.txt`) donne le jeton de langue que certains modèles attendent
en tête de phrase (`>>por<<`, `>>pob<<` pour le portugais du Brésil, `>>cmn_Hant<<` pour le chinois
traditionnel…).

Le japonais passe par l'anglais (ja-en puis en-xx). Le coréen n'est pas proposé : la conversion
de `opus-mt-tc-big-en-ko` donne un résultat illisible.

## Règles

- Licences permissives uniquement (Apache-2.0, MIT, CC BY). Pas de CC BY-NC, pas de modèle sans
  licence écrite.
- Aucun texte de jeu dans ce dépôt, ni pour tester, ni comme exemple.

## Refaire les zips

`tools/build_models.py` (outil de développement, Python avec `ctranslate2`, `transformers`,
`sentencepiece`, `torch`) : télécharge les modèles d'origine, les convertit, écrit les zips et
`models.json`.
