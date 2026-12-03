from typing import Optional, Type, cast
from cx_Oracle import Connection, DatabaseError
from data.basic.model_dataclasses import Person, Movie, Review


def write_people(
    people: list[Person],
    connection: Connection,
    table_name: Optional[str] = "people",
    create: bool = True,
) -> None:
    table_name = table_name if table_name is not None else "people"
    cursor = connection.cursor()

    if create:
        try:
            cursor.execute(f"DROP TABLE {table_name} CASCADE CONSTRAINTS PURGE")
        except DatabaseError:
            pass
        cursor.execute(f"""
            CREATE TABLE {table_name} (
                ID VARCHAR2(8) PRIMARY KEY,
                NAME VARCHAR2(50),
                AGE NUMBER(5),
                MALE NUMBER(1)
            )
        """)

    cursor.executemany(
        f"INSERT INTO {table_name} (id, name, age, male) VALUES (:1, :2, :3, :4)",
        [(p.id, p.name, p.age, int(p.male)) for p in people],
    )
    connection.commit()


def read_people(
    connection: Connection,
    table_name: Optional[str] = "people",
) -> list[Person]:
    table_name = table_name if table_name is not None else "people"
    cursor = connection.cursor()
    cursor.execute(f"SELECT id, name, age, male FROM {table_name}")
    return [
        Person(row[0], row[1], int(row[2]), bool(row[3]))
        for row in cursor.fetchall()
    ]


def write_movies(
    movies: list[Movie],
    connection: Connection,
    table_name: Optional[str] = "movies",
    create: bool = True,
) -> None:
    table_name = table_name if table_name is not None else "movies"
    cursor = connection.cursor()

    if create:
        try:
            cursor.execute(f"DROP TABLE {table_name} CASCADE CONSTRAINTS PURGE")
        except DatabaseError:
            pass
        cursor.execute(f"""
            CREATE TABLE {table_name} (
                MOVIE_ID VARCHAR2(8) PRIMARY KEY,
                TITLE VARCHAR2(100),
                GENRE VARCHAR2(30),
                RELEASE_YEAR NUMBER(4),
                DURATION_MIN NUMBER(4)
            )
        """)

    cursor.executemany(
        f"INSERT INTO {table_name} (movie_id, title, genre, release_year, duration_min) "
        f"VALUES (:1, :2, :3, :4, :5)",
        [(m.movie_id, m.title, m.genre, m.release_year, m.duration_min) for m in movies],
    )
    connection.commit()


def read_movies(
    connection: Connection,
    table_name: Optional[str] = "movies",
) -> list[Movie]:
    table_name = table_name if table_name is not None else "movies"
    cursor = connection.cursor()
    cursor.execute(f"SELECT movie_id, title, genre, release_year, duration_min FROM {table_name}")
    return [
        Movie(row[0], row[1], row[2], int(row[3]), int(row[4]))
        for row in cursor.fetchall()
    ]


def write_reviews(
    reviews: list[Review],
    connection: Connection,
    table_name: Optional[str] = "reviews",
    create: bool = True,
    people_table: str = "people",
    movies_table: str = "movies",
) -> None:
    table_name = table_name if table_name is not None else "reviews"
    cursor = connection.cursor()

    if create:
        try:
            cursor.execute(f"DROP TABLE {table_name} CASCADE CONSTRAINTS PURGE")
        except DatabaseError:
            pass
        cursor.execute(f"""
            CREATE TABLE {table_name} (
                REVIEW_ID VARCHAR2(8) PRIMARY KEY,
                PERSON_ID VARCHAR2(8) NOT NULL,
                MOVIE_ID VARCHAR2(8) NOT NULL,
                RATING NUMBER(2),
                RECOMMENDED NUMBER(1),
                CONSTRAINT fk_{table_name}_person FOREIGN KEY (PERSON_ID) REFERENCES {people_table}(ID),
                CONSTRAINT fk_{table_name}_movie FOREIGN KEY (MOVIE_ID) REFERENCES {movies_table}(MOVIE_ID)
            )
        """)

    cursor.executemany(
        f"INSERT INTO {table_name} (review_id, person_id, movie_id, rating, recommended) "
        f"VALUES (:1, :2, :3, :4, :5)",
        [(r.review_id, r.person_id, r.movie_id, r.rating, int(r.recommended)) for r in reviews],
    )
    connection.commit()


def read_reviews(
    connection: Connection,
    table_name: Optional[str] = "reviews",
) -> list[Review]:
    table_name = table_name if table_name is not None else "reviews"
    cursor = connection.cursor()
    cursor.execute(f"SELECT review_id, person_id, movie_id, rating, recommended FROM {table_name}")
    return [
        Review(row[0], row[1], row[2], int(row[3]), bool(row[4]))
        for row in cursor.fetchall()
    ]


def write(
    entities: list[object],
    connection: Connection,
    table_name: Optional[str] = None,
    create: bool = True,
) -> None:
    if not entities:
        return
    if isinstance(entities[0], Person):
        write_people([cast(Person, e) for e in entities], connection, table_name=table_name, create=create)
    elif isinstance(entities[0], Movie):
        write_movies([cast(Movie, e) for e in entities], connection, table_name=table_name, create=create)
    elif isinstance(entities[0], Review):
        write_reviews([cast(Review, e) for e in entities], connection, table_name=table_name, create=create)
    else:
        raise RuntimeError("Unknown type of entity")


def read(
    entity_type: Type[object],
    connection: Connection,
    table_name: Optional[str] = None,
) -> list[object]:
    if entity_type == Person:
        return read_people(connection, table_name=table_name)
    elif entity_type == Movie:
        return read_movies(connection, table_name=table_name)
    elif entity_type == Review:
        return read_reviews(connection, table_name=table_name)
    else:
        raise RuntimeError("Unknown type of entity")