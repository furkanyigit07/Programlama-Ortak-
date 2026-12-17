import unittest

from metotlar.liste_metotlari import liste_metotlarini_goster


class ListeMetotlariTesti(unittest.TestCase):
    def test_islemler(self):
        sonuc = liste_metotlarini_goster()
        self.assertEqual(sonuc["baslangic"], [1, 2, 4])
        self.assertEqual(sonuc["ekleme"], [1, 2, 4, 5])
        self.assertEqual(sonuc["araya_ekleme"], [1, 2, 3, 4, 5])
        self.assertEqual(sonuc["silme"], [1, 3, 4, 5])
        self.assertEqual(sonuc["ters_cevirme"], [5, 4, 3, 1])
        self.assertEqual(sonuc["siralama"], [1, 3, 4, 5])
        self.assertEqual(sonuc["temizleme"], [])


if __name__ == "__main__":
    unittest.main()
