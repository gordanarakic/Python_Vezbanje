from pathlib import Path



class IspisUFajl:
    def __init__(self,fajlRezultata):
            
            putanja = Path("rezultati")
            putanja.mkdir(parents=True, exist_ok=True)
            self.fajlRezultata=putanja/fajlRezultata
            self.fajlRezultata.touch(exist_ok=True)


    def ispisRezultataPython(self,glavna_lista,set_prekoracenja):
        with open(self.fajlRezultata,'w',encoding="utf-8") as rezultat:
            for i in glavna_lista:
                ruter,mera,prosek,max=i
                rezultat.write(f"{ruter}    {mera}      {prosek}    {max}\n")  
            rezultat.write(f"Ruteri koji su prekoracili prag su:{set_prekoracenja}\n\n\n")    

    def ispisRezultataPolars(self,df):
        with open(self.fajlRezultata,'a',encoding="utf-8") as rezultat:
            rezultat.write(str(df)+"\n\n\n")

    def ispis_upita(self,upit):
        with open(self.fajlRezultata,'a',encoding="utf-8") as rez:
            for i in upit:
                for j in range(len(i)):
                    rez.write(f"{i[j]}\t\t")
                rez.write("\n")
            rez.write("\n\n")