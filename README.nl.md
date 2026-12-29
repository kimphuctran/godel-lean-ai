# Wat kan een bewijscontroleur garanderen? Gödel, Lean en AI

[English](README.md) · [Français](README.fr.md) · Nederlands · [Tiếng Việt](README.vi.md)

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · Univ. Lille, ENSAIT, GEMTEX · IAD, Dong A University

[Open het interactieve lab](https://kimphuctran.github.io/godel-lean-ai/?lang=nl) · Gödelcodering, controle in Lean Web en simulator van zes AI-situaties (EN/FR/NL/VI).

[Engelse preprint](paper/preprint.pdf) · [Vietnamese vertaling](paper/preprint-vi.pdf) · [XeLaTeX-bronbestanden](paper/) · [Code en resultaten](reproducibility/)

Een gebruiker krijgt om 12.00 uur toegang. Een minuut later wordt die toestemming ingetrokken. Om 12.02 uur ziet de server nog steeds een toegangsbewijs dat niet verlopen is. Welke informatie heeft de server nodig om te beslissen?

Vergelijk dit met een computer die een miljoen mogelijke bewijzen heeft onderzocht zonder een geldig bewijs te vinden. Wanneer mag de computer besluiten dat er geen bewijs bestaat? Een kort lemma verbindt beide vragen. Het maakt onderscheid tussen wat uit de waarnemingen volgt en wat een algoritme kan berekenen.

## Zes even waarschijnlijke situaties

De server ziet drie paren. Bij het eerste paar moet hij beide aanvragen toestaan en bij het laatste beide weigeren. Bij het middelste paar ziet hij twee identieke aanvragen die een tegengestelde beslissing vereisen. Wie altijd moet beslissen, heeft hoogstens **5 van de 6** keer gelijk. Wie geen fouten mag maken, kan in **4 van de 6** gevallen beslissen. Als actuele informatie het middelste paar onderscheidt en geldig blijft tot de uitvoering, kan de server alle zes aanvragen correct afhandelen.

## De berekeningen herhalen

Voer de eerste opdracht uit in de hoofdmap met Python 3.8 of hoger. Deze vergelijkt de uitvoer van vier programma’s met de opgeslagen resultaten. De tweede opdracht controleert ook drie Lean-bestanden met de [aangegeven versie](reproducibility/lean-toolchain).

```sh
python3 -I run_checks.py
python3 -I run_checks.py --lean
```

Vergelijk [de statische controle](reproducibility/LeanExamples.lean) met [de versie die intrekking en geldigheidsduur controleert](reproducibility/DynamicAccess.lean). Het bewijs veronderstelt dat de server bij de uitvoering de gezaghebbende toestand kent. De redenering over onvolledigheid staat in het artikel.

Kim Phuc Tran (2026). *What a Proof Checker Can Promise: Gödel, Lean, and AI*. Preprint van 29 december 2026.
