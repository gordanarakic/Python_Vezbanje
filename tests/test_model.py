
from datetime import datetime,timezone
from monitoring.model import u_utc

def test_konverzija_datuma_normalno():
    datum="2023-01-01"
    timestamp=u_utc(datum)
    print("timestamp:", timestamp)
    print("expected:", datetime(2023,1,1,0,0,0,tzinfo=timezone.utc))
    assert timestamp==datetime(2023,1,1,0,0,0,tzinfo=timezone.utc)  

def test_konverzija_datuma_timestamp():
     assert u_utc("1672531200")==datetime(2023,1,1,0,0,0,tzinfo=timezone.utc)

