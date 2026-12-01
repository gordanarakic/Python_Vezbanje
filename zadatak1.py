import csv
import logging
import json
from datetime import datetime
from zoneinfo import ZoneInfo
import psycopg
import polars as pl
from abc import ABC, abstractmethod
import os
from dotenv import load_dotenv

load_dotenv()

logger=logging.getLogger(__name__)



'''Logging'''
def podesi_loggovanje():
    logging.basicConfig(
        level=logging.INFO,
        filename="loger.log",
        
    )
    logging.FileHandler("loger.log",mode="w")


#====PROVERA ISPRAVNOSTI====
class ProveraIspravnosti:

    def provera_ispravnosti(self,fajl):
        rezultat=any('' in i for i in fajl)
        #rezultat=False
        brojac=0
        
        for i in fajl:
            if not (i[0].startswith("router_")):
                brojac+=1
        if brojac>0:
            rezultat=True
        try:
            for i in fajl:
                float(i[3])
        except ValueError:
            rezultat=True
        return rezultat


#====KONVERZIJA DATUMA====
class KonverzijaDatuma:
    def __init__(self,zona):
        self.zona=ZoneInfo(zona)

    def konverzija_datuma(self,merenja):
        for i in merenja:
            if i[1].isnumeric():
                dat=datetime.fromtimestamp(int(i[1]),tz=self.zona)
                
                i[1]=dat.strftime("%Y-%m-%dT%H:%M:%S")
        return merenja


#====CITANJE FAJLA====
class CitanjeFajla(ABC):
    def __init__(self,fajl):
        self.fajl=fajl

    @abstractmethod
    def citanje(self):
        pass

class CitanjeCSVFajla(CitanjeFajla):

    def citanje(self):
        try:
            with open(self.fajl) as csvfile:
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
            with open(self.fajl,'r') as jsonFile:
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
            df=pl.read_csv(self.fajl)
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


#====UCITAVANJA OD KORISNIKA====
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

#====ISPIS U FAJL====
class IspisUFajl:
    def __init__(self,fajlRezultata):
        self.fajlRezultata=fajlRezultata
        open(self.fajlRezultata,'w').close()

    def ispisLosihMerenja(self,merenje):
        with open(self.fajlRezultata,'a') as rezultat:
            brojac=1
            for i in merenje:
                for j in merenje[brojac:]:
                    if i[0]==j[0] and i[1]==j[1] and i[2]==j[2]:
                        print("duplikat:", i, j)
                        rezultat.write(f"Lose merenje ima ruter {i[0]} gde je za datum {i[1]} i merenje {i[2]} vrednost u jednom merenju {i[3]} a u drugom {j[3]}\n")
                brojac+=1 


    def ispisRezultata(self,glavna_lista,set_prekoracenja):
        with open(self.fajlRezultata,'a') as rezultat:
            for i in glavna_lista:
                ruter,mera,prosek,max=i
                rezultat.write(f"{ruter}     {mera}      {prosek}    {max}\n")  
            rezultat.write(f"Ruteri koji su prekoracili prag su:{set_prekoracenja}\n")

class ispisUFajlPolars:
    def __init__(self,fajlRezultata):
        self.fajlRezultata=fajlRezultata
        open(self.fajlRezultata,'w').close()

    def ispisRezultata(self,df):
        with open(self.fajlRezultata,'a') as rezultat:
            rezultat.write(str(df))

class ispisUFajlBaza:
    def __init__(self,fajlRezultata):
        self.fajlRezultata=fajlRezultata
        open(self.fajlRezultata,'w').close()

    def ispis_upita(self,upit):
        with open(self.fajlRezultata,"a") as rez:
            for i in upit:
                for j in range(len(i)):
                    rez.write(f"{i[j]}\t\t")
                rez.write("\n")
            rez.write("\n\n")

#====ANALIZA UREDJAJA====
class AnalizaUredjaja:
    def __init__(self,metrika='cpu'):
        self.metrika=metrika

    def metrike(self,merenja):
        uredjaji=set()
        for i in merenja:
            uredjaji.add(i[0])
        lista_uredjaja=sorted(list(uredjaji))

        glavna_lista=[]
        
        for ur in lista_uredjaja:
            v=[]
            for i in merenja:
                if i[0]==ur and i[2].startswith(self.metrika):
                    v.append(float(i[3]))
            if v==[]:
                continue
            glavna_lista.append([ur,len(v),round(sum(v)/len(v),2),max(v)])
        return glavna_lista

    def prekoraceni_uredjaji(self,prag,merenja):
        set_prekoracenja=set()
        for i in merenja:
            if i[2].startswith(self.metrika) and float(i[3])>prag:
                set_prekoracenja.add(i[0])
        return set_prekoracenja

class AnalizaUredjajaPolars:
    def izvestaj(self,df):
        df1=df.group_by("device_id").agg(
                pl.col("device_id").count().alias("broj_merenja"),
                pl.col("value").mean().alias("prosek"),
                pl.col("value").max().alias("najveci")
            )
        return df1

class AnalizaUredjajaBaza:
    baza=ispisUFajlBaza("rezultati.txt")
    def __init__(self,conn):
        self.conn=conn

    def pregled_uredjaja(self):
        upit="""select d.device_id,d.name,d.location,d.device_type,count(m.id) as broj_merenja
        from devices d
        left join measurements m on d.device_id=m.device_id
        group by d.device_id
        order by d.device_id asc
        """
        with self.conn.cursor() as cur:
            cur.execute(upit)
            self.baza.ispis_upita(cur.fetchall())

    def max_cpu_po_uredjaju(self):
        upit="""select d.device_id,MAX(m.value)
        from devices d
        inner join measurements m on d.device_id=m.device_id
        where metric_name LIKE 'cpu%'
        group by d.device_id
        order by d.device_id"""  

        with self.conn.cursor() as cur:
            cur.execute(upit)
            self.baza.ispis_upita(cur.fetchall())

    def merenja_po_satu(self):
        upit="""select date_trunc('hour',timestamp_utc) as vreme_po_satu, count(*) as broj_merenja
        from measurements
        group by vreme_po_satu
        order by vreme_po_satu"""

        with self.conn.cursor() as cur:
            cur.execute(upit)
            self.baza.ispis_upita(cur.fetchall())

    def uredjaji_bez_merenja(self):
        upit="""select d.device_id,d.name,d.location,d.device_type
        from devices d
        left join measurements m on d.device_id=m.device_id
        group by d.device_id
        having count(m.id)=0
        order by d.device_id asc"""

        with self.conn.cursor() as cur:
            cur.execute(upit)
            self.baza.ispis_upita(cur.fetchall())

    def prosek_cpu_po_lokaciji(self):
        upit="""select d.location,ROUND(AVG(m.value),2) as prosecno_opterecenje
        from devices d
        left JOIN measurements m on m.device_id=d.device_id and m.metric_name LIKE 'cpu%'
        GROUP BY d.location"""

        with self.conn.cursor() as cur:
            cur.execute(upit)
            self.baza.ispis_upita(cur.fetchall())

#====FILTRIRANJE POLARS====
class FiltrirajePolars:
    def filtriranje_polars(self,df,metrika):
        df2=df.filter(pl.col("metric_name").str.contains(metrika))
        return df2


#====POKRETANJE MAIN====
class IzborPokretanja(ABC):
    @abstractmethod
    def pokreni(self):
        pass

class PokreniPython(IzborPokretanja):
    def __init__(self,fajl,zona,metrika):
        self.fajl=fajl
        self.zona=zona
        self.metrika=metrika

    def pokreni(self):
        merenja=citanjeFajla(self.fajl)
        if merenja is None:
            return
        merenja=KonverzijaDatuma(self.zona).konverzija_datuma(merenja)
        if ProveraIspravnosti().provera_ispravnosti(merenja)==True:
            logger.error("Podaci nisu ispravni")
            return
        else:
            print("Podaci su ispravni!")
        prag=ucitaj_prag()
        print(prag)
        glavna_lista=AnalizaUredjaja().metrike(merenja)
        prekoracenja=AnalizaUredjaja().prekoraceni_uredjaji(prag,merenja)
        ispis=IspisUFajl("rezultati.txt")
        ispis.ispisRezultata(glavna_lista,prekoracenja)   
        ispis.ispisLosihMerenja(glavna_lista)

class PokreniPolars(IzborPokretanja):
    def pokreni(self):
        df=CitanjePolarsFajla("measurements_initial.csv").citanje()
        if df is None:
            return
        df2=FiltrirajePolars().filtriranje_polars(df,"cpu")
        ispisUFajlPolars("rezultati.txt").ispisRezultata(AnalizaUredjajaPolars().izvestaj(df2))
        
class PokreniBazu(IzborPokretanja):
    def pokreni(self):
        conn=Baza().povezivanje_sa_bazom()
        if conn is None:
            return
        with conn:
            AnalizaUredjajaBaza(conn).pregled_uredjaja()
            AnalizaUredjajaBaza(conn).max_cpu_po_uredjaju()
            AnalizaUredjajaBaza(conn).merenja_po_satu()
            AnalizaUredjajaBaza(conn).uredjaji_bez_merenja()
            AnalizaUredjajaBaza(conn).prosek_cpu_po_lokaciji()


#====KONEKCIJA SA BAZOM====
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
    
       
#====MAIN====
def main():
    podesi_loggovanje()

    nacini = {
        "python": PokreniPython("measurements_initial.csv", "Asia/Kolkata","cpu"),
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

    

