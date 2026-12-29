# Que peut garantir un vérificateur de preuves ? Gödel, Lean et IA

[English](README.md) · Français · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · Univ. Lille, ENSAIT, GEMTEX · IAD, Dong A University

[Ouvrir le lab interactif](https://kimphuctran.github.io/godel-lean-ai/?lang=fr) · Codage de Gödel, vérification dans Lean Web et simulateur des six cas (EN/FR/NL/VI).

[Prépublication en anglais](paper/preprint.pdf) · [Traduction vietnamienne](paper/preprint-vi.pdf) · [Sources XeLaTeX](paper/) · [Code et résultats](reproducibility/)

Un droit accordé à midi est révoqué à 12 h 01. À 12 h 02, le serveur voit encore un ticket dont la date d’expiration n’est pas passée. De quelle information a-t-il besoin pour trancher ?

La question fait écho à celle d’un ordinateur qui a examiné un million de preuves possibles sans en trouver une seule. Peut-il conclure qu’il n’en existe aucune ? Un lemme relie les deux exemples en distinguant ce que les observations déterminent de ce qu’un algorithme peut calculer.

## Six situations équiprobables

Le serveur distingue trois paires de situations. Dans la première, il faut autoriser les deux demandes. Dans la dernière, il faut les refuser toutes les deux. Au milieu, les décisions correctes sont opposées alors que les observations sont identiques. Une règle qui tranche toujours réussit au mieux dans **5 cas sur 6**. Une règle qui exclut toute erreur peut trancher dans **4 cas sur 6**. Une mise à jour qui distingue les deux cas ambigus permet de traiter les six demandes si elle reste valable au moment de l’exécution.

## Reproduire les calculs

Depuis la racine du dépôt, la première commande compare les sorties de quatre programmes Python aux résultats enregistrés. Python 3.8 ou une version ultérieure suffit. La seconde commande vérifie également les trois fichiers Lean avec la [version indiquée](reproducibility/lean-toolchain).

```sh
python3 -I run_checks.py
python3 -I run_checks.py --lean
```

Comparer [le contrôle statique](reproducibility/LeanExamples.lean) et [le contrôle avec révocation et expiration](reproducibility/DynamicAccess.lean). La preuve suppose que l’état fourni fait autorité au moment de l’exécution. Les arguments sur l’incomplétude figurent dans le texte.

Kim Phuc Tran (2026). *What a Proof Checker Can Promise: Gödel, Lean, and AI*. Prépublication du 29 décembre 2026.
