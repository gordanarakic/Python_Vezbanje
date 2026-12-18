from monitoring.analiza import AnalizaUredjaja,AnalizaUredjajaPolars
import polars as pl
from monitoring.model import Metrika,Measurement

def test_analiza_metrika_celibr():
    m=AnalizaUredjaja(Metrika.CPU_USAGE_PCT)
    redovi=[["uredjaj1","2023-01-01 12:00:00","cpu_usage_pct",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage_pct",70],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage_pct",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage_pct",90]]
    merenja=[Measurement.from_row(row) for row in redovi]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.0, 70.0],
                       ['uredjaj2', 2, 85.0, 90.0]]

def test_analiza_metrika_decimalni(): 
    m=AnalizaUredjaja(Metrika.CPU_USAGE_PCT)
    redovi=[["uredjaj1","2023-01-01 12:00:00","cpu_usage_pct",50.5],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage_pct",70.2],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage_pct",80.8],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage_pct",90.1]]
    merenja=[Measurement.from_row(row) for row in redovi]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.35, 70.2],
                       ['uredjaj2', 2, 85.45, 90.1]]

def test_sortiranje_uredjaja():
    m=AnalizaUredjaja(Metrika.CPU_USAGE_PCT)
    redovi=[["uredjaj2","2023-01-01 12:00:00","cpu_usage_pct",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage_pct",70],
              ["uredjaj3","2023-01-01 12:10:00","cpu_usage_pct",80],
              ["uredjaj1","2023-01-01 12:15:00","cpu_usage_pct",90]]
    merenja=[Measurement.from_row(row) for row in redovi]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 80.0, 90.0],
                       ['uredjaj2', 1, 50.0, 50.0],
                       ['uredjaj3', 1, 80.0, 80.0]]

def test_prekoraceni_uredjaji():
    m=AnalizaUredjaja(Metrika.CPU_USAGE_PCT)
    redovi=[["uredjaj1","2023-01-01 12:00:00","cpu_usage_pct",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage_pct",70],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage_pct",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage_pct",90]]
    merenja=[Measurement.from_row(row) for row in redovi]
    prag=75
    rezultat=m.prekoraceni_uredjaji(prag,merenja)
    assert rezultat=={'uredjaj2'}

def test_druge_metrike():
    m=AnalizaUredjaja(Metrika.CPU_USAGE_PCT)
    redovi=[["uredjaj1","2023-01-01 12:00:00","cpu_usage_pct",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage_pct",70],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage_pct",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage_pct",90]]
    merenja=[Measurement.from_row(row) for row in redovi]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.0, 70.0],
                       ['uredjaj2', 2, 85.0, 90.0]]

def test_uredjaj_bez_merenja():
    m=AnalizaUredjaja(Metrika.CPU_USAGE_PCT)
    redovi=[["uredjaj1","2023-01-01 12:00:00","cpu_usage_pct",50], 
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage_pct",70],
              ["uredjaj3","2023-01-01 12:10:00","temperature_c",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage_pct",90]]
    merenja=[Measurement.from_row(row) for row in redovi]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.0, 70.0],
                       ['uredjaj2', 1, 90.0, 90.0]]


def test_filtriranje_polars():
    df=pl.DataFrame({
        "device_id": ["uredjaj1", "uredjaj2", "uredjaj3"],
        "metric_name": ["cpu_usage_pct", "cpu_usage_pct", "temperature_c"],
        "value": [50, 70, 80]
    })
    filtered_df=AnalizaUredjajaPolars(Metrika.CPU_USAGE_PCT).filtriranje_polars(df)
    assert filtered_df.shape[0] == 2
    assert filtered_df.shape[1] == 3
    assert all(filtered_df["metric_name"]==Metrika.CPU_USAGE_PCT.value)

def test_izvestaj_polars():
    df=pl.DataFrame({
        "device_id": ["uredjaj1", "uredjaj1", "uredjaj2", "uredjaj2"],
        "metric_name": ["cpu_usage_pct", "cpu_usage_pct", "cpu_usage_pct", "cpu_usage_pct"],
        "value": [50, 70, 80, 90]
    })
    report_df=AnalizaUredjajaPolars(Metrika.CPU_USAGE_PCT.value).izvestaj_polars(df)
    assert report_df.shape[0] == 2
    assert report_df.shape[1] == 4
    assert report_df.columns == ["device_id", "broj_merenja", "prosek", "najveci"]
    assert report_df.filter(pl.col("device_id") == "uredjaj1").item(0,1)== 2
    assert report_df.filter(pl.col("device_id") == "uredjaj1").item(0,2)== 60.0
    assert report_df.filter(pl.col("device_id") == "uredjaj1").item(0,3)== 70.0