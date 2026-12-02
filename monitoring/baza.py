import os
from dotenv import load_dotenv
import psycopg
from monitoring.logovanje import logger

load_dotenv()


class Baza:
    def __init__(self):
        self.host=os.getenv("HOST")
        self.user=os.getenv("USER")
        self.dbname=os.getenv("DBNAME")
        self.port=os.getenv("PORT")
        self.password=os.getenv("PASSWORD")

    def povezivanje_sa_bazom(self):
        try:
            conn=psycopg.connect(host=self.host,user=self.user, dbname=self.dbname,port=self.port, password=self.password)
        except psycopg.OperationalError as e:
            logger.error("Povezivanje sa bazom nije uspelo")
            return None
        logger.info("Povezano sa bazom")
        return conn