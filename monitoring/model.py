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

@dataclass(frozen=True)
class Measurement:
    device_id: str
    timestamp: datetime
    metric: Metrika
    value: float

    @property
    def identitet(self):
        return (self.device_id, self.timestamp, self.metric)

    @classmethod
    def from_row(cls, red):
        device_id=red[0]
        timestamp=u_utc(str(red[1]))
        metric=Metrika(red[2])
        value=float(red[3])
        return cls(device_id, timestamp, metric, value)
