from classes import Igra


def zapocni_igru():
    igra = Igra()
    runda_broj = 0

    while True:
        runda_broj += 1
        print(f"=== RUNDA {runda_broj} ===")
        igra.runda()

        for igrac in igra.igraci:
            igrac.bodovanje(igra.dupla)
            igrac.pokupio_stihova = 0
            igrac.raub = False

        pobjednik = None
        for igrac in igra.igraci:
            if igrac.bodovi <= 0:
                pobjednik = igrac
                break

        print("\n=== Trenutni bodovi ===")
        for igrac in igra.igraci:
            print(f"{igrac.ime}: ima {igrac.bodovi}")
        print("=======================")

        if pobjednik:
            print(f"\n{pobjednik.ime} je pobjednik!!!")
            while True:
                igraj_opet = input("\nZelis li ponovno igrati? (da/ne): ").lower()
                if igraj_opet == "da":
                    for igrac in igra.igraci:
                        igrac.bodovi = 20
                    print("\nNova igra pocinje!\n")
                    break
                elif igraj_opet == "ne":
                    print("Havala na igri! <3")
                    return
                else:
                    print("Unesi da ili ne")


if __name__ == "__main__":
    zapocni_igru()
