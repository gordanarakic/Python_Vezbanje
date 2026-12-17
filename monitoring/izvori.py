from typing import Protocol
import csv,json
from monitoring.provera import provera_reda
from monitoring.model import Measurement


KOLONE = ["device_id", "timestamp_utc", "metric_name", "value"]


class MeasurementSource(Protocol):
    def load(self) -> list[Measurement]:...

def redovi_u_merenja(redovi: list[list]):
    merenja=[]
    odbaceni=[]
    for red in redovi:
        provera = provera_reda(red)
        if provera is None:
            merenja.append(Measurement.from_row(red))
        else:
            odbaceni.append((red, provera))
    return merenja, odbaceni

class CsvSource:
    def __init__(self,putanja):
        self.putanja=putanja
        self.odbaceni=[]

    def load(self) -> list[Measurement]:
        with open(self.putanja,newline='',encoding="utf-8") as csvfile:
            citac=csv.reader(csvfile)
            next(citac)
            redovi=list(citac)
        merenja, self.odbaceni = redovi_u_merenja(redovi)
        return merenja


class JsonSource:
    def __init__(self, putanja):
        self.putanja = putanja
        self.odbaceni = []

    def load(self) -> list[Measurement]:
        with open(self.putanja, encoding="utf-8") as jsonFile:
            podaci = json.load(jsonFile)
        redovi = []
        for objekat in podaci:
            red = []
            for kolona in KOLONE:
                red.append(objekat.get(kolona, ""))
            redovi.append(red)
        merenja, self.odbaceni = redovi_u_merenja(redovi)
        return merenja

def izvor_za_fajl(putanja):
    if putanja.endswith(".csv"):
        return CsvSource(putanja)
    if putanja.endswith(".json"):
        return JsonSource(putanja)
    raise ValueError(f"Nepoznat format fajla")
        

    