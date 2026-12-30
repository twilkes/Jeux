"""Sauvegarde du conseil : relecture, hasard restauré, fichier illisible sans plantage."""
import pickle, random
from vlad.conseil import Conseil


class FauxChantiers:
    batiments, chantier = {}, None


def conseil_test():
    c = Conseil.__new__(Conseil)
    for k in Conseil.ETAT:
        setattr(c, k, None)
    c.semaine, c.annee = 3, 1456
    c.chantiers = FauxChantiers()
    c.hasard = random.Random(9)
    return c


def test_sauver_puis_charger_restaure_le_hasard(tmp_path):
    c = conseil_test()
    f = str(tmp_path / 'partie.sav')
    c.sauver(f)
    attendu = [c.hasard.random() for _ in range(3)]
    c.hasard = random.Random(0)
    assert c.charger_partie(f)
    assert [c.hasard.random() for _ in range(3)] == attendu
    assert c.semaine == 3


def test_protocole_lisible_par_python_3_7(tmp_path):
    c = conseil_test()
    f = tmp_path / 'partie.sav'
    c.sauver(str(f))
    assert f.read_bytes()[1] <= 4  # pickle protocole <= 4 (Python 3.7 ne lit pas le 5)


def test_sauvegarde_illisible_ne_plante_pas(tmp_path):
    f = tmp_path / 'partie.sav'
    f.write_bytes(b'pas une sauvegarde')
    c = conseil_test()
    assert c.charger_partie(str(f)) is False
    assert 'illisible' in c.message


def test_ancienne_sauvegarde_sans_hasard(tmp_path):
    c = conseil_test()
    f = tmp_path / 'partie.sav'
    etat = {k: None for k in Conseil.ETAT}
    etat.update(semaine=5, annee=1457, chantiers={'batiments': {}, 'chantier': None})
    f.write_bytes(pickle.dumps({'version': 1, 'etat': etat}, protocol=3))
    assert c.charger_partie(str(f))
    assert (c.semaine, c.annee) == (5, 1457)
