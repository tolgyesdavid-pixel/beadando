from abc import ABC, abstractmethod
from datetime import date



class Auto(ABC):
    def __init__(self, rendszam: str, tipus: str, berleti_dij: int):
        self.rendszam = rendszam
        self.tipus = tipus
        self.berleti_dij = berleti_dij

    @abstractmethod
    def __str__(self):
        pass



class Szemelvauto(Auto):
    def __init__(self, rendszam: str, berleti_dij: int, utasok_szama: int):
        super().__init__(rendszam, "Személyautó", berleti_dij)
        self.utasok_szama = utasok_szama

    def __str__(self):
        return (f"[Személyautó] Rendszám: {self.rendszam} | "
                f"Bérleti díj: {self.berleti_dij} Ft/nap | "
                f"Max. utasok: {self.utasok_szama} fő")



class Teherauto(Auto):
    def __init__(self, rendszam: str, berleti_dij: int, teherbiras: float):
        super().__init__(rendszam, "Teherautó", berleti_dij)
        self.teherbiras = teherbiras

    def __str__(self):
        return (f"[Teherautó]   Rendszám: {self.rendszam} | "
                f"Bérleti díj: {self.berleti_dij} Ft/nap | "
                f"Teherbírás: {self.teherbiras} tonna")



class Berles:
    def __init__(self, auto: Auto, datum: date):
        self.auto = auto
        self.datum = datum

    def ar(self) -> int:
        return self.auto.berleti_dij

    def __str__(self):
        return (f"Rendszám: {self.auto.rendszam} | "
                f"Típus: {self.auto.tipus} | "
                f"Dátum: {self.datum} | "
                f"Ár: {self.ar()} Ft")



class Autokolcsonzo:
    def __init__(self, nev: str):
        self.nev = nev
        self.autok: list[Auto] = []
        self.berlesek: list[Berles] = []

    def auto_hozzaadas(self, auto: Auto):
        self.autok.append(auto)

    def auto_berlese(self, rendszam: str, datum: date):
        auto = next((a for a in self.autok if a.rendszam == rendszam), None)
        if auto is None:
            print("❌ Hiba: Nem létezik ilyen rendszámú autó.")
            return None

        mar_berelt = any(
            b.auto.rendszam == rendszam and b.datum == datum
            for b in self.berlesek
        )
        if mar_berelt:
            print(f"❌ Hiba: A(z) {rendszam} rendszámú autó ezen a napon már ki van bérelve ({datum}).")
            return None

        if datum < date.today():
            print("❌ Hiba: A bérlési dátum nem lehet múltbeli.")
            return None

        berles = Berles(auto, datum)
        self.berlesek.append(berles)
        print(f"✅ Sikeres bérlés! Ár: {berles.ar()} Ft  |  Autó: {rendszam}  |  Dátum: {datum}")
        return berles

    def berles_lemondasa(self, rendszam: str, datum: date):
        berles = next(
            (b for b in self.berlesek if b.auto.rendszam == rendszam and b.datum == datum),
            None
        )
        if berles is None:
            print("❌ Hiba: Nem található ilyen bérlés (rendszám + dátum alapján).")
            return False

        self.berlesek.remove(berles)
        print(f"✅ Bérlés sikeresen lemondva: {rendszam} – {datum}")
        return True

    def berlesek_listazasa(self):
        if not self.berlesek:
            print("ℹ️  Jelenleg nincs aktív bérlés.")
            return
        print(f"\n{'='*60}")
        print(f"  {self.nev} – Aktuális bérlések ({len(self.berlesek)} db)")
        print(f"{'='*60}")
        for i, b in enumerate(self.berlesek, 1):
            print(f"  {i}. {b}")
        print(f"{'='*60}\n")



def elotoltes() -> Autokolcsonzo:
    kolcsonzo = Autokolcsonzo("Budapest AutoRent")

    # 3 autó
    a1 = Szemelvauto("ABC-123", 8000, 5)
    a2 = Szemelvauto("XYZ-456", 12000, 7)
    a3 = Teherauto("TRK-789", 20000, 3.5)

    kolcsonzo.auto_hozzaadas(a1)
    kolcsonzo.auto_hozzaadas(a2)
    kolcsonzo.auto_hozzaadas(a3)

    ma = date.today()
    from datetime import timedelta
    kolcsonzo.berlesek.append(Berles(a1, ma + timedelta(days=1)))
    kolcsonzo.berlesek.append(Berles(a2, ma + timedelta(days=2)))
    kolcsonzo.berlesek.append(Berles(a3, ma + timedelta(days=3)))
    kolcsonzo.berlesek.append(Berles(a1, ma + timedelta(days=5)))

    return kolcsonzo



def menu():
    print("\n╔══════════════════════════════╗")
    print("║    🚗 AUTÓKÖLCSÖNZŐ RENDSZER  ║")
    print("╠══════════════════════════════╣")
    print("║  1. Autó bérlése             ║")
    print("║  2. Bérlés lemondása         ║")
    print("║  3. Bérlések listázása       ║")
    print("║  0. Kilépés                  ║")
    print("╚══════════════════════════════╝")
    return input("Válassz: ").strip()


def datum_bekeres(prompt: str) -> date | None:
    szoveg = input(prompt).strip()
    try:
        return date.fromisoformat(szoveg)
    except ValueError:
        print("❌ Érvénytelen dátumformátum. Használj ÉÉÉÉ-HH-NN alakot (pl. 2025-06-15).")
        return None


def main():
    kolcsonzo = elotoltes()
    print(f"\n✅ Rendszer betöltve: {kolcsonzo.nev}")
    print(f"   Elérhető autók: {len(kolcsonzo.autok)} db | Előtöltött bérlések: {len(kolcsonzo.berlesek)} db")

    while True:
        valasztas = menu()

        if valasztas == "1":
            print("\n--- Elérhető autók ---")
            for a in kolcsonzo.autok:
                print(" ", a)
            rendszam = input("Add meg a rendszámot: ").strip().upper()
            datum = datum_bekeres("Add meg a bérlés dátumát (ÉÉÉÉ-HH-NN): ")
            if datum:
                kolcsonzo.auto_berlese(rendszam, datum)

        elif valasztas == "2":
            rendszam = input("Add meg a lemondandó bérlés rendszámát: ").strip().upper()
            datum = datum_bekeres("Add meg a bérlés dátumát (ÉÉÉÉ-HH-NN): ")
            if datum:
                kolcsonzo.berles_lemondasa(rendszam, datum)

        elif valasztas == "3":
            kolcsonzo.berlesek_listazasa()

        elif valasztas == "0":
            print("👋 Viszlát!")
            break

        else:
            print("❌ Érvénytelen választás. Kérlek 0–3 közötti számot adj meg.")


if __name__ == "__main__":
    main()