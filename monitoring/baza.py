import os
from dotenv import load_dotenv
import psycopg
from monitoring.logovanje import logger

load_dotenv()


def povezivanje_sa_bazom():
    try:
        conn=psycopg.connect(host=os.getenv("DB_HOST"),user=os.getenv("DB_USER"), dbname=os.getenv("DB_NAME"),port=os.getenv("DB_PORT"), password=os.getenv("DB_PASSWORD"))
    except psycopg.OperationalError as e:
        logger.error("Povezivanje sa bazom nije uspelo")
        return None
    logger.info("Povezano sa bazom")
    return conn