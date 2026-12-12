from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly

def luo_peli(tyyppi, voittoraja=5):
    pelit = {"a": KPSPelaajaVsPelaaja,
             "b": KPSTekoaly,
             "c": KPSParempiTekoaly}
    
    if tyyppi not in pelit:
        return None

    return pelit[tyyppi](voittoraja)
        
