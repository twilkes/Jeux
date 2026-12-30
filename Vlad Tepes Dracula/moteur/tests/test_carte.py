"""Chemins (A*) et zones connexes sur la grille de passage 256x256."""
from vlad.jeu import Carte


def carte_avec_mur(x, y0, y1):
    bloque = bytearray(65536)
    for y in range(y0, y1):
        bloque[y * 256 + x] = 1
    return Carte.depuis_grille(bloque)


def test_chemin_en_ligne_droite():
    c = Carte.depuis_grille()
    ch = c.chemin((10, 10), (20, 10))
    assert ch[-1] == (20, 10)
    assert len(ch) == 10


def test_chemin_diagonal():
    ch = Carte.depuis_grille().chemin((0, 0), (5, 5))
    assert ch == [(i, i) for i in range(1, 6)]


def test_chemin_contourne_un_mur():
    c = carte_avec_mur(15, 0, 30)
    ch = c.chemin((10, 10), (20, 10))
    assert ch is not None and ch[-1] == (20, 10)
    assert all(not c.bloque[y * 256 + x] for x, y in ch)
    assert max(y for _, y in ch) >= 30  # passe sous le bout du mur


def test_pas_de_coupe_d_angle():
    bloque = bytearray(65536)
    bloque[10 * 256 + 11] = 1  # (11, 10)
    bloque[11 * 256 + 10] = 1  # (10, 11)
    c = Carte.depuis_grille(bloque)
    ch = c.chemin((10, 10), (11, 11))
    assert ch is None or (11, 11) != ch[0]  # la diagonale entre deux cases bloquées est interdite


def test_destination_bloquee_ou_inaccessible():
    c = carte_avec_mur(15, 0, 256)
    assert c.chemin((10, 10), (15, 10)) is None  # case bloquée
    assert c.chemin((10, 10), (20, 10), limite=5000) is None  # de l'autre côté d'un mur complet
    assert c.zone((10, 10)) != c.zone((20, 10))
    assert c.zone((15, 10)) == 0


def test_taille_de_zone_et_poche():
    bloque = bytearray(65536)
    for x in range(100, 105):  # carré creux de 5x5 : une poche de 3x3 au milieu
        for y in range(100, 105):
            if x in (100, 104) or y in (100, 104):
                bloque[y * 256 + x] = 1
    c = Carte.depuis_grille(bloque)
    assert c.taille_zone((102, 102)) == 9
    assert c.taille_zone((0, 0)) == 65536 - 25


def test_poser_drapeau_recalcule_les_zones():
    c = carte_avec_mur(15, 0, 256)
    assert c.zone((10, 10)) != c.zone((20, 10))
    c.poser_drapeau(15, 10, 0)  # brèche dans le mur
    assert c.zone((10, 10)) == c.zone((20, 10))
