from dateutil.parser import parse


def validiraj(merenja):
    ispravni=[]
    odbaceni=dict()
    for i in merenja:
        provera=provera_praznina(i)
        datum=provera_datuma(i)
        cpu=provera_cpu(i)
        ingress=provera_ingress(i)
        value=provera_value(i)
        if provera is None and datum is None and cpu is None and ingress is None and value is None:
            ispravni.append(i)
        else:
            if provera is not None:
                odbaceni[f"{i}"]=provera
            if datum is not None:
                odbaceni[f"{i}"]=datum
            if cpu is not None:
                odbaceni[f"{i}"]=cpu
            if ingress is not None:
                odbaceni[f"{i}"]=ingress
            if value is not None:
                odbaceni[f"{i}"]=value
    brojac=1
    brisanje=[]
    for i in ispravni:
        for j in ispravni[brojac:]:
            if i[0]==j[0] and i[1]==j[1] and i[2]==j[2]:
                if i[3]==j[3]:
                    odbaceni[f"{j}"]="Duplikat merenja"
                    brisanje.append(j)
                else:
                    odbaceni[f"{i}"]="Duplikat merenja sa razlicitim vrednostima"
                    odbaceni[f"{j}"]="Duplikat merenja sa razlicitim vrednostima"
                    brisanje.append(i)
                    brisanje.append(j)
                
        brojac+=1 
    for item in brisanje:
        ispravni.remove(item)
    return ispravni, odbaceni


def provera_praznina(red):
    if red[0]=="":
        return "Device id je prazan"
    if red[2]=="":
        return "Metrika je prazna"
    if red[3]=="":
        return "Vrednost merenja je prazna"
    return None


def provera_datuma(red):
    try:
        datum = red[1]
        datum=parse(datum)
        return None
    except:
        return "Datum nije validan"


def provera_cpu(red):
    if red[2].startswith("cpu"):
        try:
            vrednost=float(red[3])
            if vrednost<0 or vrednost>100:
                return "Vrednost cpu merenja nije validna"
            else:
                return None
        except ValueError:
            return "Vrednost cpu merenja nije validna"
    else:
        return None


def provera_ingress(red):
    if red[2].startswith("ingress"):
        try:
            vrednost=float(red[3])
            if vrednost<0:
                return "Vrednost ingress merenja nije validna"
            else:
                return None
        except ValueError:
            return "Vrednost ingress merenja nije validna"
    else:
        return None


def provera_value(red):
    try:
        vrednost=float(red[3])
        return None
    except ValueError:
        return "Vrednost merenja nije broj"