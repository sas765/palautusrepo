import argparse

from pelin_luonti import luo_peli
from web import kaynnista


def pelaa_komentorivilla():
    while True:
        print("""Valitse pelataanko
 (a) Ihmistä vastaan
 (b) Tekoälyä vastaan
 (c) Parannettua tekoälyä vastaan
Muilla valinnoilla lopetetaan""")

        vastaus = input()

        if vastaus not in ("a", "b", "c"):
            break

        voittoraja = kysy_voittoraja()
        peli = luo_peli(vastaus, voittoraja)

        print(f"Peli päättyy, kun toinen pelaajista saavuttaa {voittoraja} voittoa ja johtaa ainakin kahdella pisteellä.")
        peli.pelaa()


def kysy_voittoraja():
    while True:
        try:
            voittoraja = int(input("Kuinka monella voitolla peli päättyy? "))
            if voittoraja >= 3:
                return voittoraja
        except ValueError:
            pass
        print("Anna kokonaisluku, joka on vähintään 3.")


def main():
    parser = argparse.ArgumentParser(description="Kivi-paperi-sakset-peli")
    parser.add_argument("--cli", action="store_true", help="käynnistä komentorivipeli")
    parser.add_argument("--host", default="127.0.0.1", help="web-palvelimen osoite")
    parser.add_argument("--port", type=int, default=8000, help="web-palvelimen portti")
    args = parser.parse_args()

    if args.cli:
        pelaa_komentorivilla()
    else:
        kaynnista(args.host, args.port)


if __name__ == "__main__":
    main()
