from abc import ABC, abstractmethod
from monitoring.provera import validiraj
from monitoring.logovanje import logger
from monitoring.ulaz import ucitaj_prag
from monitoring.analiza import AnalizaUredjaja, AnalizaUredjajaBaza, filtriranje_polars,izvestaj_polars
from monitoring.ispis import IspisUFajl
from monitoring.baza import povezivanje_sa_bazom
from monitoring.citanje import CitanjePolarsFajla
from monitoring.model import Metrika
from monitoring.izvori import izvor_za_fajl



class IzborPokretanja(ABC):
    @abstractmethod
    def pokreni(self):
        pass

class PokreniPython(IzborPokretanja):
    def __init__(self,fajl,metrika):
        self.fajl=fajl
        self.metrika=metrika

    def pokreni(self):
        izvor=izvor_za_fajl(self.fajl)
        try:
            merenja=izvor.load()
        except FileNotFoundError:
            logger.error(f"Fajl {self.fajl} nije nadjen!")
        ispravni,odbaceni=validiraj(merenja)
        ukupno_odbaceni=odbaceni+izvor.odbaceni
        for key,value in ukupno_odbaceni:
            logger.warning(f"Merenje {key} je odbaceno zbog: {value}")
        prag=ucitaj_prag()
        analiza=AnalizaUredjaja(self.metrika)
        glavna_lista=analiza.metrike(ispravni)
        prekoracenja=analiza.prekoraceni_uredjaji(prag,ispravni)
        ispis=IspisUFajl("rezultati.txt")
        ispis.ispisRezultataPython(glavna_lista,prekoracenja)   

class PokreniPolars(IzborPokretanja):
    def pokreni(self):
        df=CitanjePolarsFajla("podaci/measurements_initial.csv").citanje()
        if df is None:
            return
        df2=filtriranje_polars(df, Metrika.CPU_USAGE_PCT)
        IspisUFajl("rezultati.txt").ispisRezultataPolars(izvestaj_polars(df2))

class PokreniBazu(IzborPokretanja):
    def pokreni(self):
        conn=povezivanje_sa_bazom()
        if conn is None:
            return
        with conn:
            analiza=AnalizaUredjajaBaza(conn)
            analiza.pregled_uredjaja()
            analiza.max_cpu_po_uredjaju()
            analiza.merenja_po_satu()
            analiza.uredjaji_bez_merenja()
            analiza.prosek_cpu_po_lokaciji()