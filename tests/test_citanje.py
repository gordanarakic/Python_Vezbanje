from monitoring.citanje import citanjeFajla, CitanjePolarsFajla
import pytest

def test_citanje_csv(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("uredjaj,datum,metrika,vrednost\nuredjaj1,2023-01-01,cpu,50\nuredjaj2,2023-01-02,memory,70",encoding="utf-8")
    
    merenja = citanjeFajla(str(csv_file))
    
    assert merenja == [['uredjaj1', '2023-01-01', 'cpu', '50'], ['uredjaj2', '2023-01-02', 'memory', '70']]

def test_citanje_json(tmp_path):
    json_file = tmp_path / "test.json"
    json_file.write_text('[{"uredjaj": "uredjaj1", "datum": "2023-01-01", "metrika": "cpu", "vrednost": 50}, {"uredjaj": "uredjaj2", "datum": "2023-01-02", "metrika": "memory", "vrednost": 70}]',encoding="utf-8")
    
    merenja = citanjeFajla(str(json_file))
    
    assert merenja == [['uredjaj1', '2023-01-01', 'cpu', 50], ['uredjaj2', '2023-01-02', 'memory', 70]]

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
        citanjeFajla(str(unknown_file))
    assert str(excinfo.value) == "Nepoznat format fajla!"
