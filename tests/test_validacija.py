from monitoring.provera import provera_praznina, provera_datuma, provera_cpu, provera_ingress, provera_value,validiraj

def test_praznina_uredjaj():
    merenja = ['', '2023-01-01', 'cpu_usage_pct', 50]
    ispis=provera_praznina(merenja)
    assert ispis == "Device id je prazan"

def test_praznina_metrika():
    merenja = ['uredjaj1', '2023-01-01', '', 50]
    ispis=provera_praznina(merenja)
    assert ispis == "Metrika je prazna"

def test_praznina_vrednost():
    merenja = ['uredjaj1', '2023-01-01', 'cpu_usage_pct', '']
    ispis=provera_praznina(merenja)
    assert ispis == "Vrednost merenja je prazna"

def test_neispravan_datum():
    merenja = ['uredjaj1', '2023-13-01', 'cpu_usage_pct', 50]
    ispis=provera_datuma(merenja)
    assert ispis == "Datum nije validan"

def test_neispravan_cpu():
    merenja = ['uredjaj1', '2023-01-01', 'cpu_usage_pct', 150]
    ispis=provera_cpu(merenja)
    assert ispis == "Vrednost cpu merenja nije validna"

def test_neispravan_ingress():
    merenja = ['uredjaj1', '2023-01-01', 'ingress_mbps', -10]
    ispis=provera_ingress(merenja)
    assert ispis == "Vrednost ingress merenja nije validna"

def test_neispravna_vrednost():
    merenja = ['uredjaj1', '2023-01-01', 'cpu_usage_pct', 'nije_broj']
    ispis=provera_value(merenja)
    assert ispis == "Vrednost merenja nije broj"

def test_duplikati():
    merenja = [
        ['uredjaj1', '2023-01-01', 'cpu_usage_pct', 50],
        ['uredjaj1', '2023-01-01', 'cpu_usage_pct', 50],
        ['uredjaj2', '2023-01-02', 'temperature_c', 70],
        ['uredjaj2', '2023-01-02', 'temperature_c', 80]
    ]
    ispravni, odbaceni = validiraj(merenja)
    print("Ispravni:", ispravni)
    print("Odbaceni:", odbaceni)
    assert len(ispravni) == 1
    assert len(odbaceni) == 3
    assert odbaceni[list(odbaceni.keys())[0]] == "Duplikat merenja"
    assert odbaceni[list(odbaceni.keys())[1]] == "Duplikat merenja sa razlicitim vrednostima"