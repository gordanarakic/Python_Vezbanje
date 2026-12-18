from abc import ABC, abstractmethod
from monitoring.analiza import  AnalizaUredjajaBaza
from monitoring.baza import povezivanje_sa_bazom




class IzborPokretanja(ABC):
    @abstractmethod
    def pokreni(self):
        pass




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