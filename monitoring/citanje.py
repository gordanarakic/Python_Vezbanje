import polars as pl
from monitoring.logovanje import logger


class CitanjePolarsFajla:
    def __init__(self,fajl):
        self.fajl=fajl

    def citanje(self):
        try:
            df=pl.read_csv(self.fajl,encoding="utf-8")
            return df
        except FileNotFoundError:
            logger.error(f"Fajl {self.fajl} nije nadjen!")
            return None
