from monitoring.logovanje import logger

class Pipeline:
    def __init__(self,source,validator,analyzer,writer):
        self.source=source
        self.validator=validator
        self.analyzer=analyzer
        self.writer=writer

    def run(self):
        merenja=self.source.load()
        ispravni,odbaceni=self.validator(merenja)
        ukupno_odbaceni=odbaceni+self.source.odbaceni
        for key,value in ukupno_odbaceni:
            logger.warning(f"Merenje {key} je odbaceno zbog: {value}")
        rezultat=self.analyzer.analiziraj(ispravni)
        self.writer.write(rezultat)

