"""Règles de combat (stats de DRACULA.EXE) et simulation à pas fixe."""
import random
from vlad import batiments
from vlad import jeu as J


def test_degats_tir_de_siege():
    h = random.Random(3)
    valeurs = {batiments.degats_siege(10, h) for _ in range(500)}
    assert valeurs == set(range(11, 17))  # 1 à 6 + dégâts de l'unité


def test_degats_armure_et_mort(bataille):
    j = bataille([(3, 10, 10)], [(0, 11, 10)])
    chevalier, fantassin = j.unites
    attaque = J.stat(j.st, 'degats', 3)
    armure = J.stat(j.st, 'armure', 0)
    pv = fantassin.pv
    j.degats(chevalier, fantassin)
    perte = pv - fantassin.pv
    assert max(0, attaque + 1 - armure) <= perte <= max(0, attaque + 10 - armure)
    assert fantassin.cible is chevalier  # riposte
    fantassin.pv = 1
    j.hasard = random.Random(0)
    j.degats(chevalier, fantassin)
    if attaque + 10 - armure > 0 and fantassin.pv <= 0:
        assert fantassin.mort and fantassin.anim == 2 and fantassin.pv == 0


def test_vitesse_en_pixels_par_pas(bataille):
    j = bataille([(0, 10, 10)], [(0, 200, 200)])
    u = j.unites[0]
    u.chemin = [(10 + i, 10) for i in range(1, 60)]
    x0 = u.x
    for _ in range(10):
        u.avancer(J.DT, j)
    assert abs((u.x - x0) - 10 * J.stat(j.st, 'vitesse', 0)) < 1e-6  # vitesse des tables = pixels par pas


def _armees():
    joueur = [(t, 60 + 2 * (i % 5), 60 + 2 * (i // 5)) for i, t in enumerate((0, 0, 0, 0, 1, 1, 1, 3, 3, 3))]
    ennemi = [(t, 90 + 2 * (i % 5), 60 + 2 * (i // 5)) for i, t in enumerate((0, 0, 0, 0, 1, 1, 1, 1, 3, 3))]
    return joueur, ennemi


def test_bataille_se_termine(bataille):
    j = bataille(*_armees(), graine=7)
    j.attaque_generale()
    bilan = j.simuler(20 * 60 * 5)
    assert bilan['resultat'] in ('Victoire !', 'Défaite...')
    assert min(bilan['vivants']) == 0


def test_meme_graine_meme_bataille(bataille):
    bilans = []
    for _ in range(2):
        j = bataille(*_armees(), graine=42)
        j.attaque_generale()
        bilans.append(j.simuler(20 * 60 * 5))
    assert bilans[0] == bilans[1]


def test_resultat_independant_de_la_fluidite(bataille):
    """60 images/s ou 15 images/s : même nombre de pas, même bataille (le rendu ne change rien)."""
    empreintes = []
    for fps in (60, 15):
        j = bataille(*_armees(), graine=5)
        j.defiler = lambda dt: None
        j.attaque_generale()
        for _ in range(fps * 5):  # 5 secondes de jeu, bataille encore en cours
            j.mettre_a_jour(1 / fps)
        empreintes.append((j.pas_joues, j.empreinte()))
    assert empreintes[0] == empreintes[1]
    assert empreintes[0][0] == 100
    assert not j.message


def test_pc_lent_ralentit_sans_sauter_de_pas(bataille):
    j = bataille(*_armees())
    j.defiler = lambda dt: None
    j.mettre_a_jour(2.0)  # une image qui a mis 2 s : au plus RATTRAPAGE pas
    assert j.pas_joues == J.RATTRAPAGE
    assert 0 <= j.alpha <= 1


def test_affichage_interpole(bataille):
    j = bataille([(0, 10, 10)], [(0, 200, 200)])
    u = j.unites[0]
    u.avant, u.x = (100.0, 0.0), 110.0
    u.y = 0.0
    assert u.position(0.0) == (100.0, 0.0)
    assert u.position(0.5) == (105.0, 0.0)
    assert u.position(1.0) == (110.0, 0.0)


def test_attaque_generale_ignore_l_ennemi_inaccessible(bataille):
    """Un ennemi enfermé (archer sur une tour) ne bloque pas l'attaque : on va vers celui qu'on peut rejoindre."""
    bloque = bytearray(65536)
    for x in range(118, 123):
        for y in range(58, 63):
            if x in (118, 122) or y in (58, 62):
                bloque[y * 256 + x] = 1
    j = bataille([(0, 60, 60), (0, 60, 62), (3, 62, 60)], [(1, 120, 60), (0, 100, 80)],
                 carte=J.Carte.depuis_grille(bloque))
    j.attaque_generale()
    j.simuler(20 * 60 * 3)
    enferme, libre = j.unites[3], j.unites[4]
    assert libre.mort
    assert not enferme.mort  # inaccessible au corps à corps : la bataille reste inachevée, sans blocage


class FauxFort:
    """Fort minimal : deux tuiles de mur, porte déjà tombée (assez pour choisir une cible de siège)."""
    def __init__(self):
        self.X, self.Y, self.camp = 50, 50, 1
        self.portes = []
        self.pv = {(0, 0): 255, (5, 0): 255}


def test_engins_visent_la_tour_occupee(bataille):
    """Il ne reste qu'un archer perché hors d'atteinte : la catapulte vise le mur sous lui, pas le plus proche d'elle."""
    bloque = bytearray(65536)
    for x in range(109, 114):
        for y in range(99, 104):
            if x in (109, 113) or y in (99, 103):
                bloque[y * 256 + x] = 1
    j = bataille([(6, 96, 112)], [(1, 111, 101)], carte=J.Carte.depuis_grille(bloque))
    j.fort = FauxFort()
    cible = j.cible_assaillant(j.unites[0])
    assert isinstance(cible, J.CibleMur) and (cible.dx, cible.dy) == (5, 0)
