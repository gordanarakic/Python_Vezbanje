import polars as pl
from monitoring.ispis import ispisUFajlBaza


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
    baza=ispisUFajlBaza("rezultati/rezultati.txt")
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

class FiltrirajePolars:
    def filtriranje_polars(self,df,metrika):
        df2=df.filter(pl.col("metric_name").str.contains(metrika))
        return df2