"""Python listelerinde temel metotların kullanımı."""


def liste_metotlarini_goster():
    sayilar = [1, 2, 4]
    sonuclar = {"baslangic": sayilar.copy()}

    sayilar.append(5)
    sonuclar["ekleme"] = sayilar.copy()

    sayilar.insert(2, 3)
    sonuclar["araya_ekleme"] = sayilar.copy()

    sayilar.remove(2)
    sonuclar["silme"] = sayilar.copy()

    sayilar.reverse()
    sonuclar["ters_cevirme"] = sayilar.copy()

    sayilar.sort()
    sonuclar["siralama"] = sayilar.copy()

    sayilar.clear()
    sonuclar["temizleme"] = sayilar.copy()
    return sonuclar


if __name__ == "__main__":
    for islem, sayilar in liste_metotlarini_goster().items():
        print(f"{islem.replace('_', ' ').capitalize()}: {sayilar}")
