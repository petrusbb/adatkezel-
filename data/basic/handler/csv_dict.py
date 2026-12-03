import csv
import os
from typing import Type, cast

from data.basic.model_dataclasses import Person, Movie, Review


def read_people(path: str, file_name: str = "people", extension: str = ".csv", delimiter: str = ";") -> list[Person]:
    file_name = file_name if file_name is not None else "people"
    extension = extension if extension is not None else ".csv"

    with open(os.path.join(path, file_name + extension), "r", encoding="utf-8") as file:
        rows = csv.DictReader(file, delimiter=delimiter)
        return [
            Person(row["id"], row["name"], int(row["age"]), row["male"] == "True")
            for row in rows
        ]


def write_people(people: list[Person], path: str, file_name: str = "people",
                 extension: str = ".csv", heading: bool = True, delimiter: str = ";") -> None:
    file_name = file_name if file_name is not None else "people"
    extension = extension if extension is not None else ".csv"

    with open(os.path.join(path, file_name + extension), "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "name", "age", "male"], delimiter=delimiter)
        if heading:
            writer.writeheader()
        for person in people:
            writer.writerow(person.__dict__)


def read_movies(path: str, file_name: str = "movies", extension: str = ".csv", delimiter: str = ";") -> list[Movie]:
    file_name = file_name if file_name is not None else "movies"
    extension = extension if extension is not None else ".csv"

    with open(os.path.join(path, file_name + extension), "r", encoding="utf-8") as file:
        rows = csv.DictReader(file, delimiter=delimiter)
        return [
            Movie(row["movie_id"], row["title"], row["genre"], int(row["release_year"]), int(row["duration_min"]))
            for row in rows
        ]


def write_movies(movies: list[Movie], path: str, file_name: str = "movies",
                 extension: str = ".csv", heading: bool = True, delimiter: str = ";") -> None:
    file_name = file_name if file_name is not None else "movies"
    extension = extension if extension is not None else ".csv"

    with open(os.path.join(path, file_name + extension), "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["movie_id", "title", "genre", "release_year", "duration_min"], delimiter=delimiter
        )
        if heading:
            writer.writeheader()
        for movie in movies:
            writer.writerow(movie.__dict__)


def read_reviews(path: str, file_name: str = "reviews", extension: str = ".csv", delimiter: str = ";") -> list[Review]:
    file_name = file_name if file_name is not None else "reviews"
    extension = extension if extension is not None else ".csv"

    with open(os.path.join(path, file_name + extension), "r", encoding="utf-8") as file:
        rows = csv.DictReader(file, delimiter=delimiter)
        return [
            Review(row["review_id"], row["person_id"], row["movie_id"], int(row["rating"]), row["recommended"] == "True")
            for row in rows
        ]


def write_reviews(reviews: list[Review], path: str, file_name: str = "reviews",
                  extension: str = ".csv", heading: bool = True, delimiter: str = ";") -> None:
    file_name = file_name if file_name is not None else "reviews"
    extension = extension if extension is not None else ".csv"

    with open(os.path.join(path, file_name + extension), "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["review_id", "person_id", "movie_id", "rating", "recommended"], delimiter=delimiter
        )
        if heading:
            writer.writeheader()
        for review in reviews:
            writer.writerow(review.__dict__)


def read(entity_type: Type[object], path: str, file_name: str = None,
         extension: str = None, delimiter: str = ";") -> list[object]:
    if entity_type == Person:
        return read_people(path, file_name=file_name, extension=extension, delimiter=delimiter)
    elif entity_type == Movie:
        return read_movies(path, file_name=file_name, extension=extension, delimiter=delimiter)
    elif entity_type == Review:
        return read_reviews(path, file_name=file_name, extension=extension, delimiter=delimiter)
    else:
        raise RuntimeError("Unknown type of entity")


def write(entities: list[object], path: str, file_name: str = None, extension: str = None,
          heading: bool = True, delimiter: str = ";") -> None:
    if isinstance(entities[0], Person):
        return write_people([cast(Person, e) for e in entities], path, file_name=file_name, extension=extension,
                            heading=heading, delimiter=delimiter)
    elif isinstance(entities[0], Movie):
        return write_movies([cast(Movie, e) for e in entities], path, file_name=file_name, extension=extension,
                            heading=heading, delimiter=delimiter)
    elif isinstance(entities[0], Review):
        return write_reviews([cast(Review, e) for e in entities], path, file_name=file_name, extension=extension,
                             heading=heading, delimiter=delimiter)
    else:
        raise RuntimeError("Unknown type of entity")