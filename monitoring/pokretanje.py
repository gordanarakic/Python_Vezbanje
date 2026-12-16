from abc import ABC, abstractmethod
from monitoring.citanje import citanjeFajla
from monitoring.konverzija import konverzija_datuma
from monitoring.provera import validiraj
from monitoring.logovanje import logger
from monitoring.ulaz import ucitaj_prag
from monitoring.analiza import AnalizaUredjaja, AnalizaUredjajaBaza, filtriranje_polars,izvestaj_polars
from monitoring.ispis import IspisUFajl
from monitoring.baza import povezivanje_sa_bazom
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
        merenja=konverzija_datuma(merenja,self.zona)
        ispravni,odbaceni=validiraj(merenja)
        merenja=ispravni
        for key,value in odbaceni.items():
            logger.warning(f"Merenje {key} je odbaceno zbog: {value}")
        prag=ucitaj_prag()
        print(prag)
        glavna_lista=AnalizaUredjaja().metrike(merenja)
        prekoracenja=AnalizaUredjaja().prekoraceni_uredjaji(prag,merenja)
        ispis=IspisUFajl("rezultati.txt")
        ispis.ispisRezultataPython(glavna_lista,prekoracenja)   
        ispis.ispisLosihMerenja(merenja)

class PokreniPolars(IzborPokretanja):
    def pokreni(self):
        df=CitanjePolarsFajla("podaci/measurements_initial.csv").citanje()
        if df is None:
            return
        df2=filtriranje_polars(df,"cpu")
        IspisUFajl("rezultati.txt").ispisRezultataPolars(izvestaj_polars(df2))

class PokreniBazu(IzborPokretanja):
    def pokreni(self):
        conn=povezivanje_sa_bazom()
        if conn is None:
            return
        with conn:
            AnalizaUredjajaBaza(conn).pregled_uredjaja()
            AnalizaUredjajaBaza(conn).max_cpu_po_uredjaju()
            AnalizaUredjajaBaza(conn).merenja_po_satu()
            AnalizaUredjajaBaza(conn).uredjaji_bez_merenja()
            AnalizaUredjajaBaza(conn).prosek_cpu_po_lokaciji()