import json
import os
from datetime import datetime

SUBOR = "sklad.json"

# ──────────────────────────────────────────────
# Načítanie a uloženie dát
# ──────────────────────────────────────────────

def nacitaj_sklad():
    # Skontroluje, ci existuje JSON subor so skladom. Ak existuje,
    # otvori ho na citanie a vrati zoznam tovarov nacitany cez json.load.
    # Ak subor este neexistuje, program zacina s prazdnym skladom.
    if os.path.exists(SUBOR):
        with open(SUBOR, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def uloz_sklad(sklad):
    # Prevezme aktualny zoznam tovarov a zapise ho do JSON suboru.
    # ensure_ascii=False ponecha znaky v povodnej podobe a indent=2
    # zabezpeci prehladne formatovanie suboru.
    with open(SUBOR, "w", encoding="utf-8") as f:
        json.dump(sklad, f, ensure_ascii=False, indent=2)

def dalsi_id(sklad):
    # Vypocita dalsie volne ID. Pri prazdnom sklade vrati 1,
    # inak najde najvyssie existujuce ID a zvacsi ho o 1.
    if not sklad:
        return 1
    return max(tovar["id"] for tovar in sklad) + 1

def zober_id(sklad):
    # Pyta sa pouzivatela, ci chce ID pridelit automaticky alebo rucne.
    # Automaticka volba pouzije funkciu dalsi_id. Pri rucnom zadani
    # kontroluje, ci ID uz v sklade neexistuje, aby nevznikli duplicity.
    while True:
        print("  Chceš zadať ID ručne alebo automaticky?")
        print("  1. Automaticky (ďalšie voľné)")
        print("  2. Ručne")
        volba = input("  Voľba: ").strip()
        if volba == "1":
            return dalsi_id(sklad)
        elif volba == "2":
            while True:
                nove_id = int(input("  Zadaj ID: "))
                if any(t["id"] == nove_id for t in sklad):
                    print(f"  ID {nove_id} už existuje, zadaj iné.")
                else:
                    return nove_id
        else:
            print("  Neplatná voľba, zadaj 1 alebo 2.")

# ──────────────────────────────────────────────
# Funkcie
# ──────────────────────────────────────────────

def pridaj_tovar(sklad):
    # Nacita od pouzivatela udaje o novom tovare, vytvori z nich slovnik
    # s klucmi id, nazov, mnozstvo, lokalita, prijaty a vydanie.
    # Novy tovar prida do zoznamu sklad, ulozi zmeny do suboru a vypise potvrdenie.
    print("\n── Pridanie tovaru ──")
    nazov     = input("Názov tovaru: ").strip()
    mnozstvo  = int(input("Množstvo: "))
    lokalita  = input("Kde sa nachádza (napr. Regál A2): ").strip()
    prijaty   = input("Dátum prijatia (napr. 2025-05-08): ").strip()
    vydanie   = input("Plánované vydanie  (napr. 2025-06-01): ").strip()

    tovar = {
        "id":       zober_id(sklad),
        "nazov":    nazov,
        "mnozstvo": mnozstvo,
        "lokalita": lokalita,
        "prijaty":  prijaty,
        "vydanie":  vydanie
    }
    sklad.append(tovar)
    uloz_sklad(sklad)
    print(f"✓ Tovar '{nazov}' bol pridaný s ID {tovar['id']}.")

def zobraz_sklad(sklad):
    # Vypise prehlad vsetkych poloziek v sklade vo forme jednoduchej tabulky.
    # Ak je zoznam sklad prazdny, vypise iba informaciu, ze sklad nema ziadny tovar.
    print("\n── Zoznam tovaru ──")
    if not sklad:
        print("Sklad je prázdny.")
        return
    print(f"{'ID':<5} {'Názov':<20} {'Množstvo':<10} {'Lokalita':<15} {'Prijatý':<12} {'Vydanie':<12}")
    print("-" * 74)
    for t in sklad:
        print(f"{t['id']:<5} {t['nazov']:<20} {t['mnozstvo']:<10} {t['lokalita']:<15} {t['prijaty']:<12} {t['vydanie']:<12}")

def vyhladaj_tovar(sklad):
    # Nacita hladany text alebo ID, prevedie ho na male pismena
    # a pomocou list comprehension vyberie tovary, kde sa text nachadza
    # v nazve alebo kde sa presne zhoduje so stringovou podobou ID.
    print("\n── Vyhľadávanie ──")
    hladany = input("Zadaj názov alebo ID: ").strip().lower()
    vysledky = [t for t in sklad if hladany in t["nazov"].lower() or hladany == str(t["id"])]
    if not vysledky:
        print("Žiadny tovar nenájdený.")
    else:
        for t in vysledky:
            vypis_tovar(t)

def uprav_tovar(sklad):
    # Najde tovar podla zadaneho ID. Pri najdenej polozke ponukne upravu
    # jednotlivych hodnot; prazdny vstup znamena, ze povodna hodnota ostane.
    # Po zmene ulozi cely sklad naspat do JSON suboru.
    print("\n── Úprava tovaru ──")
    hladane_id = int(input("Zadaj ID tovaru: "))
    for t in sklad:
        if t["id"] == hladane_id:
            print(f"Upravuješ: {t['nazov']}  (Enter = ponechaj pôvodnú hodnotu)")
            nazov    = input(f"  Nový názov [{t['nazov']}]: ").strip()
            mnozstvo = input(f"  Nové množstvo [{t['mnozstvo']}]: ").strip()
            lokalita = input(f"  Nová lokalita [{t['lokalita']}]: ").strip()
            prijaty  = input(f"  Nový dátum prijatia [{t['prijaty']}]: ").strip()
            vydanie  = input(f"  Nové plánované vydanie [{t['vydanie']}]: ").strip()

            if nazov:    t["nazov"]    = nazov
            if mnozstvo: t["mnozstvo"] = int(mnozstvo)
            if lokalita: t["lokalita"] = lokalita
            if prijaty:  t["prijaty"]  = prijaty
            if vydanie:  t["vydanie"]  = vydanie

            uloz_sklad(sklad)
            print("✓ Tovar bol upravený.")
            return
    print("Tovar s týmto ID neexistuje.")

def vymaz_tovar(sklad):
    # Vyhlada tovar podla ID a pred zmazanim si vypyta potvrdenie.
    # Ak pouzivatel potvrdi volbou "a", polozku odstrani zo zoznamu
    # a aktualizovany sklad ulozi do suboru.
    print("\n── Vymazanie tovaru ──")
    hladane_id = int(input("Zadaj ID tovaru na vymazanie: "))
    for t in sklad:
        if t["id"] == hladane_id:
            potvrdenie = input(f"Naozaj vymazať '{t['nazov']}'? (a/n): ").strip().lower()
            if potvrdenie == "a":
                sklad.remove(t)
                uloz_sklad(sklad)
                print("✓ Tovar bol vymazaný.")
            else:
                print("Zrušené.")
            return
    print("Tovar s týmto ID neexistuje.")

def vypis_tovar(t):
    # Pomocna vypisovacia funkcia pre jeden konkretny tovar.
    # Ostatne funkcie ju pouzivaju, aby nemuseli opakovat rovnaky kod
    # na zobrazenie detailov polozky.
    print(f"\n  ID:       {t['id']}")
    print(f"  Názov:    {t['nazov']}")
    print(f"  Množstvo: {t['mnozstvo']}")
    print(f"  Lokalita: {t['lokalita']}")
    print(f"  Prijatý:  {t['prijaty']}")
    print(f"  Vydanie:  {t['vydanie']}")

def zobraz_podla_lokality(sklad):
    # Nacita lokalitu od pouzivatela a vyfiltruje tovary, ktore maju
    # zadany text v poli lokalita. Porovnanie robi bez rozlisovania
    # velkych a malych pismen.
    print("\n── Zobraziť tovar podľa lokality ──")
    lokalita = input("Zadaj lokalitu (napr. Regál A2): ").strip().lower()
    vysledky = [t for t in sklad if lokalita in t["lokalita"].lower()]
    if not vysledky:
        print(f"Na lokalite '{lokalita}' sa nenachádza žiadny tovar.")
    else:
        print(f"Tovar na lokalite '{lokalita}':")
        for t in vysledky:
            vypis_tovar(t)

def tovar_prichadzajuci(sklad):
    # Nacita datum a vyberie vsetky tovary, ktore maju v poli prijaty
    # presne rovnaky datum. Najdene polozky nasledne vypise cez vypis_tovar.
    print("\n── Tovar prichádzajúci v daný deň ──")
    datum = input("Zadaj dátum (napr. 2025-05-08): ").strip()
    vysledky = [t for t in sklad if t["prijaty"] == datum]
    if not vysledky:
        print(f"Žiadny tovar neprichádza dňa {datum}.")
    else:
        print(f"Tovar prichádzajúci {datum}:")
        for t in vysledky:
            vypis_tovar(t)

def tovar_odchadzajuci(sklad):
    # Nacita datum a vyberie vsetky tovary, ktore maju v poli vydanie
    # presne rovnaky datum. Sluzi na kontrolu planovaneho odchodu tovaru.
    print("\n── Tovar odchádzajúci v daný deň ──")
    datum = input("Zadaj dátum (napr. 2025-06-01): ").strip()
    vysledky = [t for t in sklad if t["vydanie"] == datum]
    if not vysledky:
        print(f"Žiadny tovar neodchádza dňa {datum}.")
    else:
        print(f"Tovar odchádzajúci {datum}:")
        for t in vysledky:
            vypis_tovar(t)

# ──────────────────────────────────────────────
# Hlavné menu
# ──────────────────────────────────────────────

def menu():
    # Hlavna riadiaca funkcia programu. Najprv nacita sklad zo suboru
    # a potom v nekonecnom cykle zobrazuje menu, cita volbu pouzivatela
    # a podla nej vola prislusne funkcie. Cyklus sa ukonci volbou 0.
    sklad = nacitaj_sklad()

    while True:
        print("\n══════════════════════════════")
        print("       SKLADOVACÍ SYSTÉM      ")
        print("══════════════════════════════")
        print("1. Pridať tovar")
        print("2. Zobraziť všetok tovar")
        print("3. Vyhľadať tovar")
        print("4. Upraviť tovar")
        print("5. Vymazať tovar")
        print("6. Tovar prichádzajúci v daný deň")
        print("7. Tovar odchádzajúci v daný deň")
        print("8. Zobraziť tovar podľa lokality")
        print("0. Ukončiť")
        print("──────────────────────────────")

        volba = input("Vyber možnosť: ").strip()

        if   volba == "1": pridaj_tovar(sklad)
        elif volba == "2": zobraz_sklad(sklad)
        elif volba == "3": vyhladaj_tovar(sklad)
        elif volba == "4": uprav_tovar(sklad)
        elif volba == "5": vymaz_tovar(sklad)
        elif volba == "6": tovar_prichadzajuci(sklad)
        elif volba == "7": tovar_odchadzajuci(sklad)
        elif volba == "8": zobraz_podla_lokality(sklad)
        elif volba == "0":
            print("Dovidenia!")
            break
        else:
            print("Neplatná voľba, skús znova.")

# ──────────────────────────────────────────────
menu()
