import os
import openpyxl
from openpyxl.workbook import Workbook
import cx_Oracle

from data.basic.generator import generate_dataset
from data.basic.model_dataclasses import Person, Movie, Review
from data.basic.handler import csv_dict, my_json, xlsx  , sql

OUTPUT_DIR = "output"


def print_details(people: list[Person], movies: list[Movie], reviews: list[Review], label: str) -> None:
    people_by_id = {p.id: p for p in people}
    movies_by_id = {m.movie_id: m for m in movies}

    print(f"\n--- {label} ---")
    for p in people[:5]:
        print(f"Néző: {p.name} ({p.age} éves, ID: {p.id})")

    for m in movies[:5]:
        print(f"Film: {m.title} [{m.genre}, {m.release_year}, {m.duration_min} perc, ID: {m.movie_id}]")

    for r in reviews[:5]:
        person_name = people_by_id.get(r.person_id).name if r.person_id in people_by_id else r.person_id
        movie_title = movies_by_id.get(r.movie_id).title if r.movie_id in movies_by_id else r.movie_id
        rec_text = "ajánlja" if r.recommended else "nem ajánlja"
        print(f"Értékelés ({r.review_id}): {person_name} -> '{movie_title}': {r.rating}/10 ({rec_text})")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Generálás (egyetlen paraméterrel)
    people, movies, reviews = generate_dataset(10)
    print(f"Generálva: {len(people)} ember, {len(movies)} film, {len(reviews)} értékelés")

    # 2. CSV írás és visszaolvasás
    csv_dict.write(people, OUTPUT_DIR)
    csv_dict.write(movies, OUTPUT_DIR)
    csv_dict.write(reviews, OUTPUT_DIR)

    p_csv = csv_dict.read(Person, OUTPUT_DIR)
    m_csv = csv_dict.read(Movie, OUTPUT_DIR)
    r_csv = csv_dict.read(Review, OUTPUT_DIR)
    print(f"CSV visszaolvasva: {len(p_csv)}, {len(m_csv)}, {len(r_csv)}")

    # 3. JSON írás és visszaolvasás
    my_json.write(people, OUTPUT_DIR)
    my_json.write(movies, OUTPUT_DIR)
    my_json.write(reviews, OUTPUT_DIR)

    p_json = my_json.read(Person, OUTPUT_DIR)
    m_json = my_json.read(Movie, OUTPUT_DIR)
    r_json = my_json.read(Review, OUTPUT_DIR)
    print(f"JSON visszaolvasva: {len(p_json)}, {len(m_json)}, {len(r_json)}")

    # 4. XLSX írás (külön munkalapokra) és visszaolvasás
    xlsx_path = os.path.join(OUTPUT_DIR, "dataset.xlsx")
    wb = Workbook()
    del wb["Sheet"]
    xlsx.write(people, wb)
    xlsx.write(movies, wb)
    xlsx.write(reviews, wb)
    wb.save(xlsx_path)

    wb_read = openpyxl.load_workbook(xlsx_path)
    p_xlsx = xlsx.read(Person, wb_read)
    m_xlsx = xlsx.read(Movie, wb_read)
    r_xlsx = xlsx.read(Review, wb_read)
    print(f"XLSX visszaolvasva: {len(p_xlsx)}, {len(m_xlsx)}, {len(r_xlsx)}")

    # Konkrét adatok kiírása a visszaolvasott listákból (pl. JSON-ból)
    print_details(p_json, m_json, r_json, "Visszaolvasott adatok (JSON)")

     # 5. Oracle SQL írás és visszaolvasás
    cx_Oracle.init_oracle_client(lib_dir=INSTANT_CLIENT_DIR)
        connection = cx_Oracle.connect(
        user=ORACLE_USER,
         password=ORACLE_PASSWORD,
         dsn=ORACLE_DSN,
     )
     try:
         sql.write(people, connection, create=True)
         sql.write(movies, connection, create=True)
         sql.write(reviews, connection, create=True)
    
         p_sql = sql.read(Person, connection)
         m_sql = sql.read(Movie, connection)
         r_sql = sql.read(Review, connection)
         print(f"Oracle SQL visszaolvasva: {len(p_sql)}, {len(m_sql)}, {len(r_sql)}")
         print("Példa értékelés SQL-ből:", r_sql[0])
     finally:
         connection.close()

if __name__ == "__main__":
    main()
