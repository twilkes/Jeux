"""Outils communs des tests : aucun fichier du jeu original n'est nécessaire.

Lancement (dans le dossier moteur) : python -m pytest tests
"""
import json, os, random, sys

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
MOTEUR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MOTEUR)

import pygame  # noqa: E402
import pytest  # noqa: E402
from vlad import jeu as J  # noqa: E402


class FauxGraphismes:
    """Juste ce dont la simulation a besoin : les tables d'animation (tables_unites.json, tirées de l'exe)."""
    def __init__(self):
        self.t = json.load(open(os.path.join(J.ICI, 'tables_unites.json'), encoding='utf-8'))

    def nb_images(self, type_, anim):
        return self.t['nb_images'][3 * type_ + anim]


class FauxSons:
    actif, pistes = False, {}

    def jouer(self, *a, **k):
        pass


def bataille_test(armee_joueur, armee_ennemie, graine=1, carte=None):
    """Bataille sur une carte vide, sans fenêtre : chaque armée est une liste de (type, case_x, case_y)."""
    j = J.Jeu.__new__(J.Jeu)
    j.hasard = random.Random(graine)
    j.retard, j.alpha, j.pas_joues, j.revele = 0.0, 1.0, 0, 0.0
    j.carte = carte or J.Carte.depuis_grille()
    j.st = json.load(open(os.path.join(J.ICI, 'stats_unites.json'), encoding='utf-8'))
    j.gfx, j.sons = FauxGraphismes(), FauxSons()
    j.affichage = pygame.Surface((J.LARGEUR * J.Z, J.HAUTEUR * J.Z))
    j.zoom, j.camera = 1.0, [0, 0]
    j.conseil, j.defense, j.fort, j.batiments = None, False, None, []
    j.projectiles, j.effets, j.reserve, j.reserve_joueur = [], [], [], []
    j.message, j.debut_selection = '', None
    j.brouillard = bytearray([2]) * (128 * 128)
    j.voir_brouillard, j.visible = True, None
    j.unites = []
    for camp, armee in ((0, armee_joueur), (1, armee_ennemie)):
        for t, cx, cy in armee:
            j.unites.append(J.Unite(t, camp, cx, cy, j.st, 0, j.hasard))
    j.reveler()
    return j


@pytest.fixture
def bataille():
    return bataille_test
