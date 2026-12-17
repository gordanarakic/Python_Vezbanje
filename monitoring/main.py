from monitoring.logovanje import podesi_loggovanje
from monitoring.pokretanje import PokreniPython, PokreniPolars, PokreniBazu
from monitoring.model import Metrika

def main():
    podesi_loggovanje()

    nacini = {
        "python": PokreniPython("podaci/measurements_initial.csv", Metrika.CPU_USAGE_PCT),
        "polars": PokreniPolars(),
        "baza":   PokreniBazu(),
    }

    izbor = input("Izaberite nacin obrade (python / polars / baza): ").strip().lower()
    nacin = nacini.get(izbor)
    if nacin is None:
        print("Nepoznat izbor!")
        return

    nacin.pokreni()

if __name__ == "__main__":
    main()