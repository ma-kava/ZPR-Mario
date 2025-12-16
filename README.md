# 🎮 Replika hry *Super Mario Bros.* v Pythonu (pygame)

## Autor
**Martin Kriššák**

## Projekt
Replika prvního levelu hry *Super Mario Bros.* vytvořená v jazyce **Python** s využitím knihovny **pygame**.

---

## Zadání
Cílem semestrální práce bylo:

- sestavit první herní level s dekoracemi a překážkami,
- napodobit animace, ovládání a responzivitu postavy Maria,
- vybavit level hudbou a původními zvukovými efekty pro Mariovy akce.

---

## Použité technologie
- **Python**
- **pygame** – knihovna pro tvorbu 2D her

---

## Popis řešení

Pro realizaci projektu byla využita knihovna **pygame**, která umožňuje vytvářet herní okno a pracovat s tzv. *surface*, na kterou jsou vykreslovány jednotlivé herní prvky. Herní grafika je uložena ve složce `graphics`, odkud jsou jednotlivé obrázky načítány a následně vykreslovány na surface.

### Tvorba levelu
Herní level je definován pomocí **CSV souboru**, který obsahuje hodnoty v rozsahu od `-1` do `38`. Každá hodnota reprezentuje konkrétní herní objekt (blok, dekoraci, překážku apod.).

CSV soubor je v programu načten do seznamu (`list`), přičemž iterací nad jeho obsahem jsou do dalšího seznamu ukládány informace o pozici jednotlivých objektů. Ty jsou následně vykresleny na herní surface.

### Hráč a herní logika
Pro práci s hráčem, jeho pohybem, animacemi a kolizemi bylo využito **objektově orientované programování**.

Třída `Mob()` obsahuje veškerou funkcionalitu potřebnou pro:
- načítání obrázků pro animace,
- správu animací,
- pohyb a skákání postavy,
- detekci a řešení kolizí s překážkami.

Tato třída je navržena obecně a lze ji v budoucnu využít i pro implementaci nepřátel.

---

## Aktuální stav projektu
Projekt v současné podobě umožňuje částečně replikovat první level legendární hry *Super Mario Bros.*.

Zatím chybí:
- možnost smrti hráče,
- vítězný stav levelu,
- nepřátelé ohrožující hráče.

Tyto prvky lze v budoucnu doplnit stejným postupem, jaký byl použit při tvorbě stávajících mechanik.
