from app.services.lexique_service import find_terms
from app.services.lexique_service import load_lexique


def test_lexique_complet_et_sans_doublon():
    termes = load_lexique()
    assert len(termes) == 117
    assert len({t.id for t in termes}) == 117
    assert all(t.explication for t in termes)


def test_trouve_un_terme_francais_sans_accent():
    noms = [t.fr for t in find_terms("Mon neuropsy m'a fait passer la figure complexe de Rey-Osterrieth et une evaluation cognitive de montreal")]
    assert "test de la figure complexe de Rey-Osterrieth" in noms
    assert "Évaluation cognitive de Montréal" in noms


def test_trouve_un_terme_anglais():
    assert [t.fr for t in find_terms("I think I have aphantasia")] == ["aphantasie"]


def test_ne_trouve_rien_dans_un_texte_banal():
    assert find_terms("Je me sens fatiguée aujourd'hui") == []
