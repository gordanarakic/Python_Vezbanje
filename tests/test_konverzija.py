from monitoring.konverzija import konverzija_datuma
from datetime import datetime

def test_konverzija_datuma_normalno():
    merenja = [['uredjaj1', '2023-01-01', 'cpu', 50], ['uredjaj2', '2023-01-02', 'memory', 70]]
    konvertovana_merenja = konverzija_datuma(merenja, "Europe/Belgrade")
    assert konvertovana_merenja == [['uredjaj1', '2023-01-01', 'cpu', 50], ['uredjaj2', '2023-01-02', 'memory', 70]]

def test_konverzija_datuma_timestamp():
    merenja = [['uredjaj1', '1672531200', 'cpu', 50], ['uredjaj2', '1672617600', 'memory', 70]]
    konvertovana_merenja = konverzija_datuma(merenja, "Europe/Belgrade") 
    assert konvertovana_merenja == [['uredjaj1', '2023-01-01T01:00:00', 'cpu', 50], ['uredjaj2', '2023-01-02T01:00:00', 'memory', 70]]

def test_drugacija_zona():
    merenja = [['uredjaj1', '1672531200', 'cpu', 50], ['uredjaj2', '1672617600', 'memory', 70]]
    konvertovana_merenja = konverzija_datuma(merenja, "America/New_York") 
    assert konvertovana_merenja == [['uredjaj1', '2022-12-31T19:00:00', 'cpu', 50], ['uredjaj2', '2023-01-01T19:00:00', 'memory', 70]]