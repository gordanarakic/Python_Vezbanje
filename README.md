# Mini Data Monitoring Platform 

Program omogućava tri načina čitanja podataka iz nekog dokumenta. Jedan je korišćenjem Python koda gde je omogućeno primanje csv i json formata dokumenta. Drugi način je korišćenjem DataFrame Polarsa, a treći upitima iz baze PostgreSQL.

U pythonu, ako je unet dokument sa lošim podacima ili koji ne postoji, tada se program prekida. Ako su podaci validni, ispisuje se to korisniku i traži mu se da unese prag za ispitivanje prekoračenja uređaja. U fajlu rezultati.txt ispisuje se tabela uređaja, broj njihovih merenja za unetu metriku, prosek vrednosti po uređaju za tu metriku kao i maksimalno izmerena vrednost. Takođe i broj uređaja koji su prekoračili zadati prag.

U polarsu se prikazuju isti rezultati kao u pythonu.

Iz baze se prikazuje pregled svih uređaja, maksimalni cpu po uređaju, broj merenja po satu, uređaji koji nemaju nijedno merenje i prosečno izmeren cpu po lokaciji.


## Pokretanje
Pri pokretanju bira se način obrade podataka (python/polars/baza).

Ako se izabere python, korisnik treba da unese prag za prekoračenje, nakon čega rezultate može da vidi u fajlu rezultati.txt, a ako se desila neka greška u loger.log

Ako se izabere polars, rezultati su odmah prikazani u fajlu rezultati.txt

Ako se izabere baza, unosi se šifra kako bi joj se pristupilo (Shi1mari*), nakon čega su rezultati takođe u fajlu rezultati.txt

## Ulazni podaci
-measurements_initial.csv
-measurements_edge_cases.csv
-measurements_initial 1.csv
-devices.csv
-JSON: measurements_initial.json
-paketi.txt
-Timestamp može da bude u obliku `2026-11-12T08:05:00Z` ili `1794470700`
-vezbe.py je pomoćni kod koji nije vezan za ovu platformu i ne treba da se pokreće

## Izlaz
-rezultati se upisuju u rezultati.txt
-greške se upisuju u loger.log