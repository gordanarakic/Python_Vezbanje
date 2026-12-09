from datetime import datetime
from zoneinfo import ZoneInfo



def konverzija_datuma(merenja,zona):
    for i in merenja:
        if i[1].isnumeric():
            dat=datetime.fromtimestamp(int(i[1]),tz=ZoneInfo(zona))    
            i[1]=dat.strftime("%Y-%m-%dT%H:%M:%S")
    return merenja