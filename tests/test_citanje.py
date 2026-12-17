from monitoring.citanje import CitanjePolarsFajla
import pytest
from monitoring.izvori import izvor_za_fajl
from monitoring.model import Measurement,Metrika
from datetime import datetime,timezone

def test_citanje_csv(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("uredjaj,datum,metrika,vrednost\nuredjaj1,2023-01-01,cpu_usage_pct,50\nuredjaj2,2023-01-02,temperature_c,70",encoding="utf-8")
    
    izvor = izvor_za_fajl(str(csv_file))
    merenja=izvor.load()
    assert merenja == [Measurement("uredjaj1", datetime(2023, 1, 1, tzinfo=timezone.utc), Metrika.CPU_USAGE_PCT, 50.0),
        Measurement("uredjaj2", datetime(2023, 1, 2, tzinfo=timezone.utc), Metrika.TEMPERATURE_C, 70.0),]



def test_citanje_json(tmp_path):
    json_file = tmp_path / "test.json"
    json_file.write_text('[{"device_id": "uredjaj1", "timestamp_utc": "2023-01-01", "metric_name": "cpu_usage_pct", "value": 50}, {"device_id": "uredjaj2", "timestamp_utc": "2023-01-02", "metric_name": "temperature_c", "value": 70}]',encoding="utf-8")
    
    izvor = izvor_za_fajl(str(json_file))
    merenja=izvor.load()
    assert merenja == [Measurement('uredjaj1', datetime(2023, 1, 1, tzinfo=timezone.utc), Metrika.CPU_USAGE_PCT, 50.0), 
                       Measurement('uredjaj2', datetime(2023, 1, 2, tzinfo=timezone.utc), Metrika.TEMPERATURE_C, 70.0)]



def test_citanje_polars_csv(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("uredjaj,datum,metrika,vrednost\nuredjaj1,2023-01-01,cpu,50\nuredjaj2,2023-01-02,memory,70",encoding="utf-8")
    
    df = CitanjePolarsFajla(str(csv_file)).citanje()
    
    assert df.shape == (2, 4)
    assert list(df.columns) == ['uredjaj', 'datum', 'metrika', 'vrednost']




def test_nepoznat_format_fajla(tmp_path):
    unknown_file = tmp_path / "test.txt"
    unknown_file.write_text("Some content",encoding="utf-8")
    
    
    with pytest.raises(ValueError) as excinfo:
        izvor=izvor_za_fajl(str(unknown_file))
        izvor.load()
    assert str(excinfo.value) == "Nepoznat format fajla"
