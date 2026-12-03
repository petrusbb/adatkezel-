import random
from typing import Optional
from faker import Faker
from data.basic.model_dataclasses import Person, Movie, Review

GENRES = ["Action", "Comedy", "Drama", "Sci-Fi", "Thriller", "Horror", "Animation"]


def generate_people(
    n: int,
    male_ratio: float = 0.5,
    locale: str = "hu_HU",
    unique: bool = True,
    min_age: int = 18,
    max_age: int = 80,
) -> list[Person]:
    assert n > 0, "n értéke pozitív kell legyen!"
    assert 0.0 <= male_ratio <= 1.0, "male_ratio 0 és 1 között legyen!"
    assert 0 <= min_age <= max_age, "Érvénytelen korhatárok!"

    fake = Faker(locale)
    people: list[Person] = []

    for _ in range(n):
        male = random.random() < male_ratio
        person_id = fake.unique.bothify("P#####") if unique else fake.bothify("P#####")
        name = fake.name_male() if male else fake.name_female()
        age = random.randint(min_age, max_age)
        people.append(Person(person_id, name[:50], age, male))

    return people


def generate_movies(
    n: int,
    locale: str = "en_US",
    unique: bool = True,
    min_year: int = 1980,
    max_year: int = 2025,
    min_duration: int = 80,
    max_duration: int = 180,
) -> list[Movie]:
    assert n > 0, "n értéke pozitív kell legyen!"
    assert 1900 <= min_year <= max_year <= 2026, "Érvénytelen évjárat-tartomány!"
    assert 30 <= min_duration <= max_duration, "Érvénytelen játékidő-tartomány!"

    fake = Faker(locale)
    movies: list[Movie] = []

    for _ in range(n):
        movie_id = fake.unique.bothify("M#####") if unique else fake.bothify("M#####")
        title = fake.sentence(nb_words=3).rstrip(".")[:100]
        genre = random.choice(GENRES)
        release_year = random.randint(min_year, max_year)
        duration_min = random.randint(min_duration, max_duration)
        movies.append(Movie(movie_id, title, genre, release_year, duration_min))

    return movies


def generate_reviews(
    n: int,
    people: Optional[list[Person]] = None,
    movies: Optional[list[Movie]] = None,
    min_rating: int = 1,
    max_rating: int = 10,
    recommended_threshold: int = 7,
    unique: bool = True,
) -> list[Review]:
    assert n > 0, "n értéke pozitív kell legyen!"
    assert 1 <= min_rating <= max_rating <= 10, "Érvénytelen értékelési skála!"

    fake = Faker()
    reviews: list[Review] = []

    person_ids = [p.id for p in people] if people else [f"P{i:05d}" for i in range(1, n + 1)]
    movie_ids = [m.movie_id for m in movies] if movies else [f"M{i:05d}" for i in range(1, n + 1)]

    for _ in range(n):
        review_id = fake.unique.bothify("R#####") if unique else fake.bothify("R#####")
        person_id = random.choice(person_ids)
        movie_id = random.choice(movie_ids)
        rating = random.randint(min_rating, max_rating)
        recommended = rating >= recommended_threshold
        reviews.append(Review(review_id, person_id, movie_id, rating, recommended))

    return reviews


def generate_dataset(n: int) -> tuple[list[Person], list[Movie], list[Review]]:
    """Egyetlen méretparaméterrel létrehozza az összekapcsolt adathalmazt."""
    people = generate_people(n, unique=True)
    movies = generate_movies(n, unique=True)
    reviews = generate_reviews(n, people=people, movies=movies, unique=True)
    return people, movies, reviews