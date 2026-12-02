from monitoring.logovanje import logger


def ucitaj_prag():
    while True:
        try:
            prag=float(input("Unesite prag kao broj izmedju 0 i 100: "))
            if prag<0 or prag>100:

                logger.error("Prag nije dobro unet")
                print("Prag nije dobro unet! Probajte ponovo")
                continue
            return prag
        except ValueError:
            logger.error("Prag nije dobro unet")
            print("Prag nije dobro unet! Probajte ponovo")