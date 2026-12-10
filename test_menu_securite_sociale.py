"""Tests sans dépendance externe du démonstrateur modulo 97."""

import unittest

from menu_securite_sociale import calculer_cle, masquer_valeur, valider_composants


class TestCalculCle(unittest.TestCase):
    def test_cle_calcul_pour_base_synthetique(self):
        base = valider_composants("1", "85", "10", "75", "001", "001")
        self.assertEqual(calculer_cle(base), f"{97 - (int(base) % 97):02d}")

    def test_cas_reste_zero_donne_cle_97(self):
        self.assertEqual(calculer_cle("0000000000000"), "97")

    def test_rejette_base_de_mauvaise_longueur_ou_non_ascii(self):
        for base in ("123", "000000000000a", "１２３４５６７８９０１２３"):
            with self.subTest(base=base), self.assertRaises(ValueError):
                calculer_cle(base)


class TestValidation(unittest.TestCase):
    def test_rejette_mois_invalide(self):
        with self.assertRaises(ValueError):
            valider_composants("1", "85", "00", "75", "001", "001")

    def test_rejette_departement_hors_perimetre(self):
        with self.assertRaises(ValueError):
            valider_composants("1", "85", "10", "99", "001", "001")

    def test_rejette_ordre_zero_sans_generation(self):
        with self.assertRaises(ValueError):
            valider_composants("1", "85", "10", "75", "001", "000")

    def test_rejette_chiffres_unicode(self):
        with self.assertRaises(ValueError):
            valider_composants("1", "８５", "10", "75", "001", "001")

    def test_base_a_la_longueur_attendue(self):
        self.assertEqual(len(valider_composants("2", "00", "01", "01", "001", "001")), 13)


class TestMasquage(unittest.TestCase):
    def test_masque_tous_les_chiffres(self):
        self.assertEqual(masquer_valeur("12345"), "*****")

    def test_refuse_texte_non_numerique(self):
        with self.assertRaises(ValueError):
            masquer_valeur("123x")


if __name__ == "__main__":
    unittest.main()
