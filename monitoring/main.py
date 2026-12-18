from monitoring.logovanje import podesi_loggovanje
from monitoring.pokretanje import PokreniBazu
from monitoring.model import Metrika
from monitoring.ulaz import ucitaj_prag
from monitoring.izvori import izvor_za_fajl
from monitoring.analiza import AnalizaUredjaja, AnalizaUredjajaPolars
from monitoring.ispis import TxtReportWriter
from monitoring.provera import validiraj
from monitoring.pipeline import Pipeline
from monitoring.logovanje import logger

def main():
    podesi_loggovanje()

    nacini = {
        "python": lambda:pokretanje_python("podaci/measurements_edge_cases.csv","rezultati/rezultati.txt",Metrika.CPU_USAGE_PCT),
        "polars": lambda:pokretanje_polars("podaci/measurements_edge_cases.csv","rezultati/rezultati.txt",Metrika.CPU_USAGE_PCT),
        "baza":   PokreniBazu().pokreni,
    }

    izbor = input("Izaberite nacin obrade (python / polars / baza): ").strip().lower()
    nacin = nacini.get(izbor)
    if nacin is None:
        print("Nepoznat izbor!")
        return
    nacin()  

def pokretanje_python(fajl,rezultati,metrika):
    prag=ucitaj_prag()
    source=izvor_za_fajl(fajl)
    analyzer=AnalizaUredjaja(metrika,prag)
    writer=TxtReportWriter(rezultati)
    pipeline=Pipeline(source,validiraj,analyzer,writer)
    try:
        pipeline.run()
    except FileNotFoundError:
        logger.error("Fajl nije nadjen!")

def pokretanje_polars(fajl,rezultati,metrika):
    source=izvor_za_fajl(fajl)
    analyzer=AnalizaUredjajaPolars(metrika)
    writer=TxtReportWriter(rezultati)
    pipeline=Pipeline(source,validiraj,analyzer,writer)
    try:
        pipeline.run()
    except FileNotFoundError:
        logger.error("Fajl nije nadjen!")
    

if __name__ == "__main__":
    main()