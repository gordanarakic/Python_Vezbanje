import polars as pl
from monitoring.ispis import IspisUFajl
from monitoring.model import Metrika
from dataclasses import dataclass

@dataclass
class RezultatAnalize:
    glavna_lista:list
    prekoracenja:set

    def __str__(self):
        ispis=""
        for i in self.glavna_lista:
            ruter,mera,prosek,max=i
            ispis=ispis+f"{ruter}    {mera}      {prosek}    {max}\n"
        ispis=ispis+f"Ruteri koji su prekoracili prag su:{self.prekoracenja}\n"
        return ispis

class AnalizaUredjaja:
    def __init__(self,metrika=Metrika.CPU_USAGE_PCT,prag=None):
        self.metrika=metrika
        self.prag=prag

    def analiziraj(self,merenja):
        glavna_lista=self.metrike(merenja)
        prekoracenja=self.prekoraceni_uredjaji(self.prag,merenja)
        return RezultatAnalize(glavna_lista,prekoracenja)


    def metrike(self,merenja):
        uredjaji=set()
        for i in merenja:
            uredjaji.add(i.device_id)
        lista_uredjaja=sorted(list(uredjaji))

        glavna_lista=[["uredjaji","merenja","prosek","max"]]
        
        for ur in lista_uredjaja:
            v=[]
            for i in merenja:
                if i.device_id==ur and i.metric==self.metrika:
                    v.append(float(i.value))
            if v==[]:
                continue
            glavna_lista.append([ur,len(v),round(sum(v)/len(v),2),max(v)])
        return glavna_lista

    def prekoraceni_uredjaji(self,prag,merenja):
        set_prekoracenja=set()
        for i in merenja:
            if i.metric==self.metrika and i.value>prag:
                set_prekoracenja.add(i.device_id)
        return set_prekoracenja



class AnalizaUredjajaBaza:
    baza=IspisUFajl("rezultati.txt")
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

class AnalizaUredjajaPolars:
    def __init__(self,metrika):
        self.metrika=metrika

    def analiziraj(self,merenja):
        df=dict()
        lista_uredjaja=[]
        lista_merenja=[]
        lista_vrednosti=[]
        for m in merenja:
            lista_uredjaja.append(m.device_id)
            lista_merenja.append(m.metric.value)
            lista_vrednosti.append(m.value)
        df["device_id"]=lista_uredjaja
        df["metric_name"]=lista_merenja
        df["value"]=lista_vrednosti
        df=pl.DataFrame(df)
        df1=self.filtriranje_polars(df)
        df2=self.izvestaj_polars(df1)
        return df2



    def filtriranje_polars(self,df):
        df2=df.filter(pl.col("metric_name")==self.metrika.value)
        return df2


    def izvestaj_polars(self,df):
        df1=df.group_by("device_id").agg(
                pl.col("device_id").count().alias("broj_merenja"),
                pl.col("value").mean().alias("prosek"),
                pl.col("value").max().alias("najveci")
                )
        return df1

    