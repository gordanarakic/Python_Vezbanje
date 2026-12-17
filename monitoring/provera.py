from dateutil.parser import parse
from monitoring.model import Metrika

def validiraj(merenja):
    ispravni=[]
    odbaceni=[]
    for i in merenja:
        cpu=provera_cpu(i)
        ingress=provera_ingress(i)
        if cpu is None and ingress is None:
            ispravni.append(i)
        else:
            if cpu is not None:
                odbaceni.append((i, cpu))
            if ingress is not None:
                odbaceni.append((i, ingress))

    brojac=1
    brisanje=[]
    for i in ispravni:
        for j in ispravni[brojac:]:
            if i.identitet==j.identitet:
                if i.value==j.value:
                    odbaceni.append((j, "Duplikat merenja"))
                    brisanje.append(j)
                else:
                    odbaceni.append((i, "Duplikat merenja sa razlicitim vrednostima"))
                    odbaceni.append((j, "Duplikat merenja sa razlicitim vrednostima"))
                    #odbaceni[f"{j}"]="Duplikat merenja sa razlicitim vrednostima"
                    brisanje.append(i)
                    brisanje.append(j)
                
        brojac+=1 
    for item in brisanje:
        ispravni.remove(item)
    return ispravni, odbaceni


def provera_reda(red):
    provera=provera_praznina(red)
    datum=provera_datuma(red)
    value=provera_value(red)
    if provera is None and datum is None and value is None:
        return None
    else:
        if provera is not None:
            return provera
        if datum is not None:
            return datum
        if value is not None:
            return value



def provera_praznina(red):
    device_id, timestamp, metric, value = red
    if device_id == "":
        return "Device id je prazan"
    if metric=="":
        return "Metrika je prazna"
    if value=="":
        return "Vrednost merenja je prazna"
    return None


def provera_datuma(red):
    device_id, timestamp, metric, value = red
    if str(timestamp).isdigit():
        return None
    try:
        datum = timestamp
        datum=parse(datum)
        return None
    except:
        return "Datum nije validan"


def provera_cpu(m):
    
    if m.metric==Metrika.CPU_USAGE_PCT:
        try:
            if m.value<0 or m.value>100:
                return "Vrednost cpu merenja nije validna"
            else:
                return None
        except ValueError:
            return "Vrednost cpu merenja nije validna"
    else:
        return None


def provera_ingress(m):
    
    if m.metric==Metrika.INGRESS_MBPS:
        try:
          
            if m.value<0:
                return "Vrednost ingress merenja nije validna"
            else:
                return None
        except ValueError:
            return "Vrednost ingress merenja nije validna"
    else:
        return None


def provera_value(red):
    device_id, timestamp, metric, value = red
    try:
        vrednost=float(value)
        return None
    except ValueError:
        return "Vrednost merenja nije broj"