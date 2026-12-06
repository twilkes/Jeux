# Carte du code — moteur

> Générée par `carte-code.py` le 06/12/2026 : ne pas modifier à la main, relancer le script.
> `nom :ligne` = définition dans le fichier du titre. `→` modules internes importés, `←` modules qui l'importent.
> Les modules de tests ne listent que leur nombre de tests.

## Vue d'ensemble

| Dossier | Modules | Lignes | Rôle |
|---|---|---|---|
| [outils](../outils) | 5 | 323 | Reconstitue une carte .MAP en image PNG à partir des tuiles de BATTLE.ART. |
| [vlad](../vlad) | 9 | 3050 | Moteur libre pour Vlad Tepes Dracula (prototype Python + pygame). |

## outils

### [outils/carte.py](../outils/carte.py) — 77 l.
Reconstitue une carte .MAP en image PNG à partir des tuiles de BATTLE.ART.
- `lire_carte(chemin)` :19
- `charger_atlas(chemin)` :29
- `dessiner(couches, atlas)` :36
- `dessiner_grille(grille)` :51
- `main()` :60

### [outils/export_hd.py](../outils/export_hd.py) — 54 l.
Exporte les graphismes de BATTLE.ART en PNG prêts à être agrandis par une IA (Real-ESRGAN, chaiNNer…
→ `vlad`, `vlad.donnees`
- `main()` :23

### [outils/extraire.py](../outils/extraire.py) — 98 l.
Extrait les fichiers de jeu de l'image CD Dracula.bin et convertit les .ART en PNG.
- `class ImageCD` :11 (3 méthodes)
- `pcx_vers_indices(d)` :50 — Décode un PCX 8 bits RLE. Renvoie (largeur, hauteur, pixels, palette RGB 768 octets).
- `ecrire_png(chemin, w, h, pixels, palette)` :67
- `main()` :77

### [outils/sprites.py](../outils/sprites.py) — 51 l.
Repère automatiquement les sprites (zones non transparentes) d'une planche .ART.
- `composantes(d, W, y0, y1)` :13
- `main()` :35

### [outils/unites.py](../outils/unites.py) — 43 l.
Exporte les animations des unités de BATTLE.ART à partir des tables extraites de DRACULA.EXE.
- `entrees(t)` :13
- `main()` :26

## vlad

### [vlad/__init__.py](../vlad/__init__.py) — 2 l.
Moteur libre pour Vlad Tepes Dracula (prototype Python + pygame).
← `outils.export_hd`, `vlad.batiments`, `vlad.conseil`, `vlad.constructions`, `vlad.jeu`, `vlad.sons`

### [vlad/__main__.py](../vlad/__main__.py) — 5 l.
→ `vlad.jeu`

### [vlad/batiments.py](../vlad/batiments.py) — 148 l.
Bâtiments des comtés (ponts, tours de guet, forts, châteaux), d'après DRACULA.EXE.
→ `vlad`, `vlad.donnees`
← `vlad.conseil`, `vlad.constructions`, `vlad.jeu`
- `class Catalogue` :22 (3 méthodes)
- `class Batiment` :40 (8 méthodes)
- `charger(source, carte, comte, cat_, liste)` :126 — Pose sur la carte les bâtiments du comté : ceux de la partie (liste d'entrées {cat, sub, site, pv})
- `degats_siege(st_degats)` :145 — Dégâts d'un tir de siège sur une tuile : 1 à 6 + dégâts de l'unité (code d'origine).

### [vlad/conseil.py](../vlad/conseil.py) — 924 l.
Écran du conseil : la carte de Valachie et ses 12 comtés (couche stratégique), d'après DRACULA.EXE.
→ `vlad`, `vlad.batiments`, `vlad.constructions`, `vlad.donnees`
← `vlad.jeu`
- `class Police` :19 — Police mesurée en unités de l'écran d'origine (640x480) mais rendue à la résolution de l'écran : (4 méthodes)
- `rect(r)` :47
- `class Conseil` :51 (45 méthodes)

### [vlad/constructions.py](../vlad/constructions.py) — 210 l.
Constructions du conseil : bâtir, améliorer et réparer ponts, tours de guet, forts et châteaux (d'a…
→ `vlad`, `vlad.batiments`
← `vlad.conseil`
- `class Chantiers` :15 (21 méthodes)

### [vlad/donnees.py](../vlad/donnees.py) — 129 l.
Accès aux fichiers du jeu d'origine : dossier extrait ou image CD (Dracula.bin).
← `outils.export_hd`, `vlad.batiments`, `vlad.conseil`, `vlad.jeu`, `vlad.sons`
- `class Source` :7 — Lit un fichier du jeu par son chemin (ex. 'ART/BATTLE.ART'), depuis un dossier ou une image .bin. (3 méthodes)
- `lire_pcx(d)` :64 — PCX 8 bits RLE -> (largeur, hauteur, pixels bytes, palette 768 octets).
- `_transposer(v, cote)` :84 — Le fichier range les cases colonne par colonne (indice = x*cote + y) ; on rend des lignes (y*cote +…
- `lire_carte(d)` :89 — Carte .MAP -> (couches de tuiles 128x128, grilles de drapeaux 256x256), indexées [y * cote + x].
- `pistes_cd(chemin_bin)` :106 — Pistes audio du CD d'après le .cue voisin : {numéro: (octet_début, octet_fin)} dans le .bin.

### [vlad/filtres.py](../vlad/filtres.py) — 134 l.
Filtres d'agrandissement du pixel art (aucune donnée du jeu ici : ce sont des algorithmes publics).
← `vlad.jeu`
- `vers_tableau(surface)` :21 — Surface pygame -> tableau (h, w, 4) float32 en alpha prémultiplié, valeurs 0..1.
- `vers_surface(t)` :35 — Tableau prémultiplié (h, w, 4) -> Surface SRCALPHA.
- `_yuva(t)` :46
- `_coin(t, q)` :53 — Coin bas-droit de chaque pixel (2xBR niveau 1). t et q sont bordés de 2 pixels.
- `xbr2(t)` :76 — Agrandit x2 un tableau prémultiplié (h, w, 4).
- `reduire2(t)` :89
- `contraste(t, force)` :95 — Masque flou : renforce un peu les contours après le lissage (force 0 = rien).
- `cubique(t, f)` :106 — Agrandissement bicubique (Catmull-Rom, séparable) x f : doux et sans escaliers, idéal pour les text…
- `agrandir(surface, facteur, marge, net, methode)` :122 — Agrandit une surface x2 ou x4 (xBR, puis sur-échantillonnage pour x2). marge = pixels de bord à rog…

### [vlad/jeu.py](../vlad/jeu.py) — 1435 l.
Prototype : bataille sur une carte de comté, avec les règles et les sons retrouvés dans DRACULA.EXE.
→ `vlad`, `vlad.batiments`, `vlad.conseil`, `vlad.donnees`, `vlad.filtres`, `vlad.sons`
← `vlad.__main__`
- `stat(st, nom, t, niveau)` :44
- `avec_bordure(img, m)` :48 — Recopie les bords d'une image sur m pixels (évite que le lissage mélange une tuile avec sa voisine).
- `class Graphismes` :63 (15 méthodes)
- `class Carte` :328 (5 méthodes)
- `class Projectile` :404 (1 méthodes)
- `class CibleMur` :424 — Une tuile de bâtiment visée par une arme de siège (se comporte comme une unité pour le combat). (1 méthodes)
- `class Unite` :439 (6 méthodes)
- `class Jeu` :546 (47 méthodes)
- `main(args)` :1402

### [vlad/sons.py](../vlad/sons.py) — 63 l.
Sons d'origine (.WG = WAV) et musique CD (pistes audio de Dracula.bin).
→ `vlad`, `vlad.donnees`
← `vlad.jeu`
- `class Sons` :7 (3 méthodes)
