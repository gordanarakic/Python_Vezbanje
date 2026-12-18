from pathlib import Path
from typing import Protocol



class IspisUFajl:
    def __init__(self,fajlRezultata):
            
            putanja = Path("rezultati")
            putanja.mkdir(parents=True, exist_ok=True)
            self.fajlRezultata=putanja/fajlRezultata
            self.fajlRezultata.touch(exist_ok=True)



    def ispis_upita(self,upit):
        with open(self.fajlRezultata,'a',encoding="utf-8") as rez:
            rez.write("\n\n")
            for i in upit:
                for j in range(len(i)):
                    rez.write(f"{i[j]}\t\t")
                rez.write("\n")
            rez.write("\n\n")


class ReportWriter(Protocol):
    def write(self,rezultat):...

class TxtReportWriter():
    def __init__(self,fajl_rezultata):
        self.fajl_rezultata=Path(fajl_rezultata)

    def write(self,rezultat):
        self.fajl_rezultata.parent.mkdir(parents=True, exist_ok=True)
        with open(self.fajl_rezultata, 'a', encoding="utf-8") as fajl:
            fajl.write("\n"+str(rezultat)+"\n")
