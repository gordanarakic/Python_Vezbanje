from enum import Enum
from dataclasses import dataclass
from datetime import datetime, timezone


class Metrika(Enum):
    CPU_USAGE_PCT = "cpu_usage_pct"
    TEMPERATURE_C = "temperature_c"
    INGRESS_MBPS = "ingress_mbps"

def u_utc(tekst):
    if tekst.isdigit():
        datum = datetime.fromtimestamp(int(tekst), tz=timezone.utc)
    else:
        datum = datetime.fromisoformat(tekst)
    if datum.tzinfo is None:
        datum = datum.replace(tzinfo=timezone.utc)
    else:
        datum = datum.astimezone(timezone.utc)
    return datum

#Skracen zapis __init__ konstruktora za klasu Measurement, sa @dataclass dekoratorom.
@dataclass(frozen=True)
class Measurement:
    device_id: str
    timestamp: datetime
    metric: Metrika
    value: float

    #Ovo se tretira kao polje pa se poziva bez zagrade, npr. m.identitet, a ne m.identitet()
    @property
    def identitet(self):
        return (self.device_id, self.timestamp, self.metric)

    #ovo je klasa metoda, pa se poziva preko klase, npr. Measurement.from_row(row), a ne preko instance
    @classmethod
    def from_row(cls, red):
        device_id=red[0]
        timestamp=u_utc(str(red[1]))
        metric=Metrika(red[2])
        value=float(red[3])
        return cls(device_id, timestamp, metric, value)

    def __str__(self):
        return str([
            self.device_id,
            self.timestamp.strftime("%Y-%m-%dT%H:%M:%SZ"),
            self.metric.value,
            self.value,
        ])
