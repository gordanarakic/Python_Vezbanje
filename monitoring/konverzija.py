from datetime import datetime
from zoneinfo import ZoneInfo

class KonverzijaDatuma:
    def __init__(self,zona):
        self.zona=ZoneInfo(zona)

    def konverzija_datuma(self,merenja):
        for i in merenja:
            if i[1].isnumeric():
                dat=datetime.fromtimestamp(int(i[1]),tz=self.zona)
                
                i[1]=dat.strftime("%Y-%m-%dT%H:%M:%S")
        return merenja