class ProveraIspravnosti:

    def provera_ispravnosti(self,fajl):
        rezultat=any('' in i for i in fajl)
        #rezultat=False
        brojac=0
        
        for i in fajl:
            if not (i[0].startswith("router_")):
                brojac+=1
        if brojac>0:
            rezultat=True
        try:
            for i in fajl:
                float(i[3])
        except ValueError:
            rezultat=True
        return rezultat