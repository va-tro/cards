# Zasad sam sve klase stavio ovdje. budem kasnije podjelio na razlicite datoteke

import random


class Card:
    def __init__(self, boja: str, karta: str, vrijednost: int):
        self.boja = boja
        self.karta = karta
        self.vrijednost = vrijednost

    ## DEBUG:
    def __str__(self) -> str:
        return f"{self.boja} {self.karta}"


class Deck:
    def __init__(self):
        self.karte = []
        boja = ["srce", "list", "bundeva", "tref"]
        karta = ["A", "K", "B", "D", "X", "IX", "VIII", "VII"]
        vrijednost = [8, 7, 6, 5, 4, 3, 2, 1]
        for b in boja:
            for k, v in zip(karta, vrijednost):
                self.karte.append(Card(b, k, v))

    def shuffle(self):
        random.shuffle(self.karte)

    def dijeli(self):
        if len(self.karte) > 0:
            return self.karte.pop(0)
        else:
            return None

    def is_empty(self):
        return len(self.karte) == 0


class Igrac:
    def __init__(self, ime):
        self.ime = ime
        self.u_ruci = []
        self.pokupio_stihova = 0
        self.ima_dodatnu_kartu = False
        self.bodovi = 20
        self.raub = False
        self.dijelim = False

    def dodaj_u_ruku(self, karta):
        self.u_ruci.append(karta)

    def uzimam_aduta(self):
        print(
            f"Igrac:\t{self.ime}\n\tu ruci ima: {[str(k) for k in self.u_ruci]}\n\tpokupio je stihova: {self.pokupio_stihova}\n\ti ima bodova: {self.bodovi}"
        )
        while True:
            x = input(f"\nUzimas li boju?\t[ da / ne ]\n").lower()
            if x == "da":
                self.raub = True
                return True
            elif x == "ne":
                return False
            else:
                print("\na bogte\nDE PRATI UPUTE!\n")
                continue

    def odbacujem_kartu(self, deck):
        odbacene_karte = []
        print("\n=================")
        print(f"{self.ime} U ruci imas: {[str(karta ) for karta in self.u_ruci]}")
        print("=================\n")
        while True:
            try:
                print("\n=================")
                odabir = input(
                    "Odaberi kartu/ karte koje ne zelis (0,1,2,3) ili 4 za, super su mi karte: "
                )
                print("=================\n")

                # Parser
                if "," in odabir:
                    index = [int(x.strip()) for x in odabir.split(",")]
                else:
                    index = [int(x) for x in odabir.split()]

                # Validacija indexa
                if all(0 <= i < len(self.u_ruci) for i in index):
                    for ind in sorted(
                        index, reverse=True
                    ):  # ukloni od najveceg do najmanjeg
                        bacena_karta = self.u_ruci.pop(ind)
                        odbacene_karte.append(bacena_karta)
                        nova_karta = deck.dijeli()
                        if nova_karta:
                            self.u_ruci.append(nova_karta)
                    return odbacene_karte
                elif odabir == "4":
                    print(f"U ruci i dalje: {[str(karta) for karta in self.u_ruci]}")
                    return []
                else:
                    print(
                        "Neispravan broj: 0 je prva karta sa lijeve. 3 je prva sa desne"
                    )
            except ValueError:
                print("Unesi brojeve razdvojene razmakom ili zarezom!")

    def igram_kartu(self, adut=None, prva_boja=None):
        if adut:
            print("=================")
            print(f"Adut je: {adut}")
            print("----------------")
        print(
            f"{self.ime} Stih/ovi:  {self.pokupio_stihova}\n   Bodovi:   {self.bodovi}"
        )
        print("=================")

        postuj_boju = self.postuj_boju(prva_boja)
        while True:
            try:
                print("=================")
                odabir = int(
                    input(
                        f"{self.ime} u ruci imas {[str(karta) for karta in self.u_ruci]}:\nOdaberi kartu (0,1,2,3)\t"
                    )
                )
                print("=================\n")

                if 0 <= odabir < len(self.u_ruci):
                    odigrana = self.u_ruci[odabir]
                    if odigrana in postuj_boju:
                        return self.u_ruci.pop(odabir)
                    else:
                        print(f"Prati =>|{prva_boja}| ")
            except ValueError:
                print("Unesi brojeve razdvojene razmakom ili zarezom!")

    def postuj_boju(self, prva_boja):
        if not prva_boja:  # Prvi igrac igra bilo koju kartu
            return self.u_ruci

        # Provjeri jel igrac ima kartu iste boje
        karte_u_boji = [karta for karta in self.u_ruci if karta.boja == prva_boja]
        if karte_u_boji:  # ak ima boju mora postivat
            return karte_u_boji
        else:
            return self.u_ruci

    def bodovanje(self, dupla=0):
        normalni_broj_bodova = 0

        if self.raub == True and self.pokupio_stihova < 2:
            normalni_broj_bodova = 4
        elif self.raub == True:
            normalni_broj_bodova = -self.pokupio_stihova
        elif self.pokupio_stihova < 1:
            normalni_broj_bodova = 2
        else:
            normalni_broj_bodova = -self.pokupio_stihova

        if dupla == 1:
            normalni_broj_bodova *= 2
        elif dupla == 2:
            normalni_broj_bodova *= 4

        self.bodovi += normalni_broj_bodova
        return

    # DEBUG:
    def print_player(self):
        return f"Igrac:\t{self.ime}\n\tu ruci ima: {[str(k) for k in self.u_ruci]}\n\tpokupio je stihova: {self.pokupio_stihova}\n\ti ima bodova: {self.bodovi}"

    def __str__(self) -> str:
        return f"{self.ime}{self.u_ruci}{self.pokupio_stihova}{self.bodovi}"


class Otvorene_karte:
    def __init__(self):
        self.karte = []

    def otvori_kartu(self, karta):
        self.karte.append(karta)

    def zadnja_otvorena_karta(self):
        return self.karte[-1] if self.karte else None


class Igra:
    def __init__(self):
        self.deck = Deck()
        self.igraci = [Igrac("P1"), Igrac("P2"), Igrac("P3"), Igrac("P4")]
        self.otvorene_karte = Otvorene_karte()
        self.stol = []
        self.odbacene_karte = []
        self.adut = None
        self.dupla = 0
        self.igrac_na_redu = 0

    def na_redu(self):
        self.igrac_na_redu = (self.igrac_na_redu + 1) % 4

    def adut_je(self):
        karta = self.otvorene_karte.zadnja_otvorena_karta()
        self.adut = karta and karta.boja

    def podijeli(self):
        self.deck.shuffle()
        # Svaki igac dobije po kartu
        for _ in range(1):
            for player in range(4):
                karta = self.deck.dijeli()
                self.igraci[player].dodaj_u_ruku(karta)

        # stavi jednu otvorenu kartu na stol
        karta = self.deck.dijeli()
        self.otvorene_karte.otvori_kartu(karta)
        print("\n=================")
        print(f"Na stolu otvorena: {self.otvorene_karte.zadnja_otvorena_karta()}")
        print("=================\n")

        # ako je otvorena karta as ili kralj: igrac koji dijeli rauba
        # karta = self.otvorene_karte.zadnja_otvorena_karta()
        if karta and karta.vrijednost >= 7:
            print(f"RAUB!!!")
            self.igraci[self.igrac_na_redu].raub = True
            self.adut_je()

        elif karta and karta.vrijednost in [5, 6]:
            print(f"Karta na stolu je: {karta}")
            if self.igraci[self.igrac_na_redu].uzimam_aduta():
                self.adut_je()
                print("\n=================")
                print(f"Adut je: {self.adut}")
                print("=================\n")

        # podijeli svakome po tri karte
        for _ in range(3):
            for player in range(4):
                karta = self.deck.dijeli()
                self.igraci[player].dodaj_u_ruku(karta)

    def uzimas_boju(self):
        # pitaj svakoga hoce li raubati
        if self.adut != None:
            return False

        while len(self.otvorene_karte.karte) <= 3:
            # karta = self.otvorene_karte.zadnja_otvorena_karta()
            for i in range(4):
                igrac_indeks = (self.igrac_na_redu + 1 + i) % 4
                igrac = self.igraci[igrac_indeks]

                print(f"\n{igrac.ime}")
                if igrac.uzimam_aduta():
                    self.adut_je()
                    print("\n=================")
                    print(f"Adut je: {self.adut}")
                    print("=================\n")
                    return False

            # ako nitko nije uzeo aduta otvori novu kartu
            if self.adut == None:
                karta = self.deck.dijeli()
                self.otvorene_karte.otvori_kartu(karta)
                print("\n=================")
                print(
                    f"Na stolu otvorena: {self.otvorene_karte.zadnja_otvorena_karta()}"
                )
                print("=================\n")

        if self.adut == None:  ## Dupla == Refa
            self.dupla += 1
            if self.dupla == 2:
                self.igraci[-1].raub = True
                print("=================\n== DuplaXDupla ==\n=================")
            print("=================\n===== Dupla =====\n=================")
            return True
        return False  # nebi trebalo doci do ovdje ali, just in case

    def raub_zamjena(self):
        if not self.adut:
            return

        print(f"\n=== Faza zamjene aduta ===")
        print(f"\n=== Adut je: {self.adut} ===")

        # djelitelj kupi Kralja ili Asa
        djelitelj = self.igraci[self.igrac_na_redu]
        if djelitelj.raub and self.otvorene_karte.karte:
            otvorena_karta = self.otvorene_karte.zadnja_otvorena_karta()
            if otvorena_karta and otvorena_karta.vrijednost >= 7:
                print(f"\n{djelitelj.ime} kupi sa stola: {otvorena_karta}")
                djelitelj.u_ruci.append(otvorena_karta)
                self.otvorene_karte.karte.pop()  # skloni sa stola
                djelitelj.ima_dodatnu_kartu = True  # kasnije se mice

        # Pitaj igraca
        otvorena_karta = self.otvorene_karte.zadnja_otvorena_karta()
        if otvorena_karta:
            for i in range(4):
                igrac_indeks = (self.igrac_na_redu + i) % 4
                igrac = self.igraci[igrac_indeks]
                # provjeri jel igrac ima VII u boji
                sedmica_u_adutu = None
                for karta in igrac.u_ruci:
                    if karta.boja == self.adut and karta.karta == "VII":
                        sedmica_u_adutu = karta
                        break

                if sedmica_u_adutu:
                    print(f"\n{igrac.ime}, imas {sedmica_u_adutu}")
                    print(f"Na stolu je: {otvorena_karta}")
                    while True:
                        zamjena = input(
                            "Zelis li zamjeniti [ VII ] sa kartom na stolu? (da/ne)"
                        ).lower()
                        if zamjena == "da":
                            igrac.u_ruci.remove(sedmica_u_adutu)
                            igrac.u_ruci.append(otvorena_karta)
                            self.otvorene_karte.karte[-1] = sedmica_u_adutu
                            print(
                                f"{igrac.ime} je zamjenio {sedmica_u_adutu} za {otvorena_karta}"
                            )
                            otvorena_karta = sedmica_u_adutu  # sedmicu bacim na stol, mozmo fora animaciju napraviti
                            break
                        elif zamjena == "ne":
                            break
                        else:
                            print("Unesi da ili ne")

    def igraci_odbacuju_karte(self):
        for igrac in self.igraci:
            ekstra_odbaceno = getattr(igrac, "ima_dodatnu_kartu", False)
            if ekstra_odbaceno:
                print(f"{igrac.ime}, imas {len(igrac.u_ruci)} karata")

            odbacene_karte = igrac.odbacujem_kartu(self.deck)
            if odbacene_karte:
                self.odbacene_karte.extend(odbacene_karte)
                print("=================")
                print(
                    f"{igrac.ime} je bacio {[str(karta) for karta in odbacene_karte]}"
                )
                print("=================")

            if ekstra_odbaceno and len(igrac.u_ruci) > 4:
                print(f"{igrac.ime}, jos uvijek imas {len(igrac.u_ruci)} karata")
                while len(igrac.u_ruci) > 4:
                    try:
                        print(f"U ruci imas: {[str(karta) for karta in igrac.u_ruci]}")
                        odabir = int(input("Odaberi jednu za bacanje (0 1 2 3 ...): "))
                        if 0 <= odabir < len(igrac.u_ruci):
                            bacena = igrac.u_ruci.pop(odabir)
                            self.odbacene_karte.append(bacena)
                            print(f"Bacio: {bacena}")
                            break
                    except ValueError:
                        print("Unesi broj")
            igrac.ima_dodatnu_kartu = False

            if len(igrac.u_ruci) != 4:
                print(f"ERROR: {igrac.ime} ima {len(igrac.u_ruci)} umjesto 4!")

    def tko_nosi_stih(self, igrane_karte, prva_boja):
        pobjednik = 0
        najjaca_karta = igrane_karte[0]

        for i, karta in enumerate(igrane_karte):
            # Adut uvijek nosi, ako ostale karte nisu adut
            if karta.boja == self.adut and najjaca_karta.boja != self.adut:
                pobjednik = i
                najjaca_karta = karta
            # Ako su obje adut veca nosi
            elif karta.boja == self.adut and najjaca_karta.boja == self.adut:
                if karta.vrijednost > najjaca_karta.vrijednost:
                    pobjednik = i
                    najjaca_karta = karta
            # Ako obje nisu adut, prva boja nosi
            elif karta.boja == prva_boja and najjaca_karta.boja != self.adut:
                if najjaca_karta.boja == prva_boja:
                    if karta.vrijednost > najjaca_karta.vrijednost:
                        pobjednik = i
                        najjaca_karta = karta
                else:
                    pobjednik = i
                    najjaca_karta = karta
        return pobjednik

    def igraci_igraju_karte(self):
        # Alternativna pravila (Igrac do djelitelja zapocinje sa bacanjem)
        # pocetni_igrac = (self.igrac_na_redu + 1) % 4
        # self.igrac_na_redu = pocetni_igrac

        # Igrac koji je zvao raub je prvi na redu
        if self.adut:
            for i, igrac in enumerate(self.igraci):
                if igrac.raub:
                    self.igrac_na_redu = i
                    break

        # Igraj cetiri runde po jednu kartu
        for _ in range(4):
            igrane_karte = []
            prva_boja = None

            # Svaki igrac igra po kartu
            for i in range(4):
                igrac_index = (self.igrac_na_redu + i) % 4
                igrac = self.igraci[igrac_index]

                karta = igrac.igram_kartu(self.adut, prva_boja)
                igrane_karte.append(karta)

                if i == 0:
                    prva_boja = karta.boja

                print(f"{igrac.ime} igra: {karta}")

            # odluci tko nosi stih
            pobjednik_index = self.tko_nosi_stih(igrane_karte, prva_boja)
            pobjednik = self.igraci[(self.igrac_na_redu + pobjednik_index) % 4]

            # Daj bodove za stih
            pobjednik.pokupio_stihova += 1
            print(f"\n{pobjednik.ime} nosi stih!")

            # tko je pokupio stih taj baca novu kartu
            self.igrac_na_redu = (self.igrac_na_redu + pobjednik_index) % 4

            # Obrisi stol (za sad)
            self.stol = []

    def runda(self):
        while True:

            self.deck = Deck()
            self.otvorene_karte = Otvorene_karte()
            self.stol = []
            self.odbacene_karte = []
            self.adut = None

            if self.dupla == 2:
                self.dupla = 0

            # resetira stanje igraca
            for igrac in self.igraci:
                igrac.u_ruci = []
                igrac.pokupio_stihova = 0
                igrac.raub = False

            self.podijeli()

            for i in self.igraci:
                i.print_player()

            doslo_do_duple = self.uzimas_boju()
            if doslo_do_duple:
                print("=================")
                print("Sljedecu rundu se duplaju bodovi!!!")
                print("=================")
                self.na_redu()
                continue

            self.raub_zamjena()
            self.igraci_odbacuju_karte()
            self.igraci_igraju_karte()
            self.na_redu()
            break


# (^_^)
