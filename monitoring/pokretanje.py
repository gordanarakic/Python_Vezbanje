from abc import ABC, abstractmethod
from monitoring.citanje import citanjeFajla
from monitoring.konverzija import KonverzijaDatuma
from monitoring.provera import ProveraIspravnosti
from monitoring.logovanje import logger
from monitoring.ulaz import ucitaj_prag
from monitoring.analiza import AnalizaUredjaja, AnalizaUredjajaPolars, AnalizaUredjajaBaza, FiltrirajePolars
from monitoring.ispis import IspisUFajl, ispisUFajlPolars
from monitoring.baza import Baza
from monitoring.citanje import CitanjePolarsFajla


class IzborPokretanja(ABC):
    @abstractmethod
    def pokreni(self):
        pass

class PokreniPython(IzborPokretanja):
    def __init__(self,fajl,zona,metrika):
        self.fajl=fajl
        self.zona=zona
        self.metrika=metrika

    def pokreni(self):
        merenja=citanjeFajla(self.fajl)
        if merenja is None:
            return
        merenja=KonverzijaDatuma(self.zona).konverzija_datuma(merenja)
        if ProveraIspravnosti().provera_ispravnosti(merenja)==True:
            logger.error("Podaci nisu ispravni")
            return
        else:
            print("Podaci su ispravni!")
        prag=ucitaj_prag()
        print(prag)
        glavna_lista=AnalizaUredjaja().metrike(merenja)
        prekoracenja=AnalizaUredjaja().prekoraceni_uredjaji(prag,merenja)
        ispis=IspisUFajl("rezultati/rezultati.txt")
        ispis.ispisRezultata(glavna_lista,prekoracenja)   
        ispis.ispisLosihMerenja(glavna_lista)

class PokreniPolars(IzborPokretanja):
    def pokreni(self):
        df=CitanjePolarsFajla("podaci/measurements_initial.csv").citanje()
        if df is None:
            return
        df2=FiltrirajePolars().filtriranje_polars(df,"cpu")
        ispisUFajlPolars("rezultati/rezultati.txt").ispisRezultata(AnalizaUredjajaPolars().izvestaj(df2))
        
class PokreniBazu(IzborPokretanja):
    def pokreni(self):
        conn=Baza().povezivanje_sa_bazom()
        if conn is None:
            return
        with conn:
            AnalizaUredjajaBaza(conn).pregled_uredjaja()
            AnalizaUredjajaBaza(conn).max_cpu_po_uredjaju()
            AnalizaUredjajaBaza(conn).merenja_po_satu()
            AnalizaUredjajaBaza(conn).uredjaji_bez_merenja()
            AnalizaUredjajaBaza(conn).prosek_cpu_po_lokaciji()