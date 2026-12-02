import logging

logger=logging.getLogger(__name__)


'''Logging'''
def podesi_loggovanje():
    logging.basicConfig(
        level=logging.INFO,
        filename="rezultati/loger.log",
        
    )
    logging.FileHandler("rezultati/loger.log",mode="w")