# --------------------------------------------------------------
# Nacitanie a ulozenie dat
# --------------------------------------------------------------

# nacitaj_sklad
# Skontroluje, ci existuje JSON subor so skladom. Ak existuje,
# otvori ho na citanie a vrati zoznam tovarov nacitany cez json.load.
# Ak subor este neexistuje, program zacina s prazdnym skladom.

# uloz_sklad
# Prevezme aktualny zoznam tovarov a zapise ho do JSON suboru.
# ensure_ascii=False ponecha znaky v povodnej podobe a indent=2
# zabezpeci prehladne formatovanie suboru.

# dalsi_id
# Vypocita dalsie volne ID. Pri prazdnom sklade vrati 1,
# inak najde najvyssie existujuce ID a zvacsi ho o 1.

# zober_id
# Pyta sa pouzivatela, ci chce ID pridelit automaticky alebo rucne.
# Automaticka volba pouzije funkciu dalsi_id. Pri rucnom zadani
# kontroluje, ci ID uz v sklade neexistuje, aby nevznikli duplicity.


# --------------------------------------------------------------
# Funkcie
# --------------------------------------------------------------

# pridaj_tovar
# Nacita od pouzivatela udaje o novom tovare, vytvori z nich slovnik
# s klucmi id, nazov, mnozstvo, lokalita, prijaty a vydanie.
# Novy tovar prida do zoznamu sklad, ulozi zmeny do suboru a vypise potvrdenie.

# zobraz_sklad
# Vypise prehlad vsetkych poloziek v sklade vo forme jednoduchej tabulky.
# Ak je zoznam sklad prazdny, vypise iba informaciu, ze sklad nema ziadny tovar.

# vyhladaj_tovar
# Nacita hladany text alebo ID, prevedie ho na male pismena
# a pomocou list comprehension vyberie tovary, kde sa text nachadza
# v nazve alebo kde sa presne zhoduje so stringovou podobou ID.

# uprav_tovar
# Najde tovar podla zadaneho ID. Pri najdenej polozke ponukne upravu
# jednotlivych hodnot; prazdny vstup znamena, ze povodna hodnota ostane.
# Po zmene ulozi cely sklad naspat do JSON suboru.

# vymaz_tovar
# Vyhlada tovar podla ID a pred zmazanim si vypyta potvrdenie.
# Ak pouzivatel potvrdi volbou "a", polozku odstrani zo zoznamu
# a aktualizovany sklad ulozi do suboru.

# vypis_tovar
# Pomocna vypisovacia funkcia pre jeden konkretny tovar.
# Ostatne funkcie ju pouzivaju, aby nemuseli opakovat rovnaky kod
# na zobrazenie detailov polozky.

# zobraz_podla_lokality
# Nacita lokalitu od pouzivatela a vyfiltruje tovary, ktore maju
# zadany text v poli lokalita. Porovnanie robi bez rozlisovania
# velkych a malych pismen.

# tovar_prichadzajuci
# Nacita datum a vyberie vsetky tovary, ktore maju v poli prijaty
# presne rovnaky datum. Najdene polozky nasledne vypise cez vypis_tovar.

# tovar_odchadzajuci
# Nacita datum a vyberie vsetky tovary, ktore maju v poli vydanie
# presne rovnaky datum. Sluzi na kontrolu planovaneho odchodu tovaru.


# --------------------------------------------------------------
# Hlavne menu
# --------------------------------------------------------------

# menu
# Hlavna riadiaca funkcia programu. Najprv nacita sklad zo suboru
# a potom v nekonecnom cykle zobrazuje menu, cita volbu pouzivatela
# a podla nej vola prislusne funkcie. Cyklus sa ukonci volbou 0.
