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

        peli = luo_peli(vastaus)

        if not peli:
            break

        print(
            "Peli loppuu kun pelaaja antaa virheellisen siirron eli jonkun muun kuin k, p tai s"
        )
        
        peli.pelaa()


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
