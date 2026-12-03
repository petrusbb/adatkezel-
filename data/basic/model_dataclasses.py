from dataclasses import dataclass, field


@dataclass
class Person:
    id: str = field(hash=True)
    name: str = field(repr=True, compare=False)
    age: int = field(repr=True, compare=False)
    male: bool = field(default=True, repr=True, compare=False)


@dataclass
class Movie:
    movie_id: str = field(hash=True)
    title: str = field(repr=True, compare=False)
    genre: str = field(repr=True, compare=False)
    release_year: int = field(repr=True, compare=False)
    duration_min: int = field(repr=True, compare=False)


@dataclass
class Review:
    review_id: str = field(hash=True)
    person_id: str = field(repr=True, compare=False)
    movie_id: str = field(repr=True, compare=False)
    rating: int = field(repr=True, compare=False)
    recommended: bool = field(default=True, repr=True, compare=False)

    # # 5. Oracle SQL írás és visszaolvasás
    # #cx_Oracle.init_oracle_client(lib_dir=INSTANT_CLIENT_DIR)
    # connection = cx_Oracle.connect(
    #     user=ORACLE_USER,
    #     password=ORACLE_PASSWORD,
    #     dsn=ORACLE_DSN,
    # )
    # try:
    #     sql.write(people, connection, create=True)
    #     sql.write(movies, connection, create=True)
    #     sql.write(reviews, connection, create=True)
    #
    #     p_sql = sql.read(Person, connection)
    #     m_sql = sql.read(Movie, connection)
    #     r_sql = sql.read(Review, connection)
    #     print(f"Oracle SQL visszaolvasva: {len(p_sql)}, {len(m_sql)}, {len(r_sql)}")
    #     print("Példa értékelés SQL-ből:", r_sql[0])
    # finally:
    #     connection.close()