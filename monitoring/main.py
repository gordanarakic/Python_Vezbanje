from monitoring.logovanje import podesi_loggovanje
from monitoring.pokretanje import PokreniPython, PokreniPolars, PokreniBazu

def main():
    podesi_loggovanje()

    nacini = {
        "python": PokreniPython("podaci/measurements_edge_cases.csv", "Europe/Belgrade", "cpu"),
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