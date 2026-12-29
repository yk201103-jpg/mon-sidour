# Mon sidour

Sidour de rite séfarade (Edot HaMizra'h) pour la semaine et le Chabbat : chaque passage en hébreu vocalisé avec sa phonétique française, et des instructions en français.

## Le site

`index.html` et `data.json` à la racine forment le site complet. Aucune étape de construction n'est nécessaire pour l'héberger.

## Régénérer le contenu

    cd src
    python3 build.py

- `he.json` : texte source (Sefaria).
- `translit.py` : phonétique française à partir de la vocalisation.
- `config.py` : découpage des offices, instructions, passages réservés au minyan.
- `rub_extra.json` : traductions des indications hébraïques.
- `build.py` : assemble le tout dans `../data.json`.

## État de la relecture

- Semaine, version essentielle : phonétique relue.
- Semaine, version complète : non relue.
- Chabbat : non relu.
- Les instructions de pratique n'ont pas été validées par un rabbin.

La phonétique est produite automatiquement et contient des erreurs. Le texte hébreu fait foi.

## Source et licence du texte

Texte hébreu : Siddur Edot HaMizrach, d'après [Sefaria](https://www.sefaria.org/Siddur_Edot_HaMizrach), éditions Torat Emet (CC BY-NC) et Shaliehsaboo. Usage non commercial uniquement.
