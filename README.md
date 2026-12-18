# Mini Data Monitoring Platform 
Program analizira merenja mrežnih uređaja (rutera) i ispisuje izveštaj. Podaci se mogu obraditi na tri načina:

Jedan je korišćenjem Python koda gde je omogućeno primanje csv i json formata dokumenta. Drugi način je korišćenjem DataFrame Polarsa, a treći upitima iz baze PostgreSQL.

U pythonu ako su podaci validni, ispisuje se to korisniku i traži mu se da unese prag za ispitivanje prekoračenja uređaja. U fajlu rezultati.txt ispisuje se tabela uređaja, broj njihovih merenja za unetu metriku, prosek vrednosti po uređaju za tu metriku kao i maksimalno izmerena vrednost. Takođe i broj uređaja koji su prekoračili zadati prag.

U polarsu se prikazuju isti rezultati kao u pythonu.

Iz baze se prikazuje pregled svih uređaja, maksimalni cpu po uređaju, broj merenja po satu, uređaji koji nemaju nijedno merenje i prosečno izmeren cpu po lokaciji.

Za podatke sa lošim vrednostima vrši se validacija pa se loši redovi izbacuju i u loggeru se vidi koji red je izbačen i zbog čega

## Baza u Dockeru
PostgreSQL ne mora da se instalira na računar. Baza radi u Docker kontejneru, a sve što je potrebno da se napravi nalazi se u projektu:

* docker-compose.yml opisuje kontejner: image postgres:19, port, promenljive okruženja i volume za podatke
* init.sql pravi tabele devices i measurements i puni ih podacima. Izvršava se automatski samo pri prvom pokretanju, kad je baza prazna.

Pokretanje: docker compose up -d

Pri prvom pokretanju Docker preuzima postgres image, pravi bazu monitoring i izvršava init.sql.

Podešavanja za bazu se nalaze u .env i čita ih docker-compose.yml


## Pokretanje
Pokreće se kodom python -m monitoring.main

Pri pokretanju bira se način obrade podataka (python/polars/baza).

Ako se izabere python, korisnik treba da unese prag za prekoračenje, nakon čega rezultate može da vidi u fajlu rezultati.txt, a ako se desila neka greška u loger.log

Ako se izabere polars ili baza , rezultati su odmah prikazani u fajlu rezultati.txt

## Pravila kvaliteta
Red se odbacuje ako:
- je `device_id` ili `metric_name` prazan, ili metrika nije poznata
- timestamp nije validan (datum bez zone smatra se UTC-om)
- vrednost nije broj
- `cpu_usage_pct` nije između 0 i 100
- `ingress_mbps` je negativan

Identitet merenja je `device_id + timestamp_utc + metric_name`:
- isti identitet i ista vrednost → prvo merenje ostaje, ostala su duplikati
- isti identitet i različite vrednosti → sva merenja se odbacuju kao konflikt

Odbačeni redovi upisuju se u `rezultati/loger.log` sa razlogom. Program se ne prekida.


## Testovi
Napravljeni su testovi za analizu metrika, učitavanje csv i json fajlova, validaciju loših podataka i konverziju datuma

Testovi se pokreću komandom pytest -v

## Ulazni podaci
- measurements_initial.csv
- measurements_edge_cases.csv
- measurements_initial 1.csv
- devices.csv
- JSON: measurements_initial.json
- paketi.txt
- Timestamp može da bude u obliku `2026-11-12T08:05:00Z` ili `1794470700`
- vezbe.py je pomoćni kod koji nije vezan za ovu platformu i ne treba da se pokreće

## Izlaz
- rezultati se upisuju u rezultati.txt
- greške se upisuju u loger.log