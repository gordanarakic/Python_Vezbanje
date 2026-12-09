import json
import csv
from abc import ABC, abstractmethod
import polars as pl
from monitoring.logovanje import logger

class CitanjeFajla(ABC):
    def __init__(self,fajl):
        self.fajl=fajl

    @abstractmethod
    def citanje(self):
        pass

class CitanjeCSVFajla(CitanjeFajla):

    def citanje(self):
        try:
            with open(self.fajl,encoding="utf-8") as csvfile:
                citac=csv.reader(csvfile)
                next(citac)
                merenja=list(citac)
            return merenja
        except FileNotFoundError:
            logger.error(f"Fajl {self.fajl} nije nadjen!")
            return None

class CitanjeJSONFajla(CitanjeFajla):

    def citanje(self):
        try:
            with open(self.fajl,'r',encoding="utf-8") as jsonFile:
                nova_lista=json.load(jsonFile)
                merenja=list()
                for i in nova_lista:
                     merenja.append(list(i.values()))
            
            return merenja
        except FileNotFoundError:
            logger.error(f"Fajl {self.fajl} nije nadjen!")
            return None

class CitanjePolarsFajla(CitanjeFajla):
    def __init__(self,fajl):
        self.fajl=fajl

    def citanje(self):
        try:
            df=pl.read_csv(self.fajl,encoding="utf-8")
            return df
        except FileNotFoundError:
            logger.error(f"Fajl {self.fajl} nije nadjen!")
            return None

def citanjeFajla(fajl):
    if fajl.endswith(".csv"):
        return CitanjeCSVFajla(fajl).citanje()
    if fajl.endswith(".json"):
        return CitanjeJSONFajla(fajl).citanje()
    raise ValueError("Nepoznat format fajla!")