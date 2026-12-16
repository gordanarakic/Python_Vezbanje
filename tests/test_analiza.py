from monitoring.analiza import AnalizaUredjaja, filtriranje_polars, izvestaj_polars
import polars as pl

def test_analiza_metrika_celibr():
    m=AnalizaUredjaja("cpu")
    merenja=[["uredjaj1","2023-01-01 12:00:00","cpu_usage",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage",70],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage",90]]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.0, 70.0],
                       ['uredjaj2', 2, 85.0, 90.0]]

def test_analiza_metrika_decimalni():
    m=AnalizaUredjaja("cpu")
    merenja=[["uredjaj1","2023-01-01 12:00:00","cpu_usage",50.5],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage",70.2],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage",80.8],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage",90.1]]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.35, 70.2],
                       ['uredjaj2', 2, 85.45, 90.1]]

def test_sortiranje_uredjaja():
    m=AnalizaUredjaja("cpu")
    merenja=[["uredjaj2","2023-01-01 12:00:00","cpu_usage",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage",70],
              ["uredjaj3","2023-01-01 12:10:00","cpu_usage",80],
              ["uredjaj1","2023-01-01 12:15:00","cpu_usage",90]]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 80.0, 90.0],
                       ['uredjaj2', 1, 50.0, 50.0],
                       ['uredjaj3', 1, 80.0, 80.0]]

def test_prekoraceni_uredjaji():
    m=AnalizaUredjaja("cpu")
    merenja=[["uredjaj1","2023-01-01 12:00:00","cpu_usage",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage",70],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage",90]]
    prag=75
    rezultat=m.prekoraceni_uredjaji(prag,merenja)
    assert rezultat=={'uredjaj2'}

def test_druge_metrike():
    m=AnalizaUredjaja("cpu")
    merenja=[["uredjaj1","2023-01-01 12:00:00","cpu_usage",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage",70],
              ["uredjaj2","2023-01-01 12:10:00","cpu_usage",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage",90]]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.0, 70.0],
                       ['uredjaj2', 2, 85.0, 90.0]]

def test_uredjaj_bez_merenja():
    m=AnalizaUredjaja("cpu")
    merenja=[["uredjaj1","2023-01-01 12:00:00","cpu_usage",50],
              ["uredjaj1","2023-01-01 12:05:00","cpu_usage",70],
              ["uredjaj3","2023-01-01 12:10:00","temperature",80],
              ["uredjaj2","2023-01-01 12:15:00","cpu_usage",90]]
    rezultat=m.metrike(merenja)
    assert rezultat==[['uredjaji', 'merenja', 'prosek', 'max'],
                       ['uredjaj1', 2, 60.0, 70.0],
                       ['uredjaj2', 1, 90.0, 90.0]]


def test_filtriranje_polars():
    df=pl.DataFrame({
        "device_id": ["uredjaj1", "uredjaj2", "uredjaj3"],
        "metric_name": ["cpu_usage", "cpu_usage", "temperature"],
        "value": [50, 70, 80]
    })
    filtered_df=filtriranje_polars(df, "cpu")
    assert filtered_df.shape[0] == 2
    assert filtered_df.shape[1] == 3
    assert all(filtered_df["metric_name"].str.starts_with("cpu"))

def test_izvestaj_polars():
    df=pl.DataFrame({
        "device_id": ["uredjaj1", "uredjaj1", "uredjaj2", "uredjaj2"],
        "metric_name": ["cpu_usage", "cpu_usage", "cpu_usage", "cpu_usage"],
        "value": [50, 70, 80, 90]
    })
    report_df=izvestaj_polars(df)
    assert report_df.shape[0] == 2
    assert report_df.shape[1] == 4
    assert report_df.columns == ["device_id", "broj_merenja", "prosek", "najveci"]
    assert report_df.filter(pl.col("device_id") == "uredjaj1").item(0,1)== 2
    assert report_df.filter(pl.col("device_id") == "uredjaj1").item(0,2)== 60.0
    assert report_df.filter(pl.col("device_id") == "uredjaj1").item(0,3)== 70.0