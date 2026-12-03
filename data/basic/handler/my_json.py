import json
import os
from typing import Type, cast

from data.basic.model_dataclasses import Person, Movie, Review


def write_people(people: list[Person], path: str, file_name: str = "people",
                 extension: str = ".json", pretty: bool = True) -> None:
    file_name = file_name if file_name is not None else "people"
    extension = extension if extension is not None else ".json"

    with open(os.path.join(path, file_name + extension), "w", encoding="utf-8") as file:
        json.dump([person.__dict__ for person in people], file, indent=2 if pretty else None, ensure_ascii=False)


def read_people(path: str, file_name: str = "people", extension: str = ".json") -> list[Person]:
    file_name = file_name if file_name is not None else "people"
    extension = extension if extension is not None else ".json"

    with open(os.path.join(path, file_name + extension), "r", encoding="utf-8") as file:
        return json.load(file, object_hook=lambda d: Person(**d))


def write_movies(movies: list[Movie], path: str, file_name: str = "movies",
                 extension: str = ".json", pretty: bool = True) -> None:
    file_name = file_name if file_name is not None else "movies"
    extension = extension if extension is not None else ".json"

    with open(os.path.join(path, file_name + extension), "w", encoding="utf-8") as file:
        json.dump([movie.__dict__ for movie in movies], file, indent=2 if pretty else None, ensure_ascii=False)


def read_movies(path: str, file_name: str = "movies", extension: str = ".json") -> list[Movie]:
    file_name = file_name if file_name is not None else "movies"
    extension = extension if extension is not None else ".json"

    with open(os.path.join(path, file_name + extension), "r", encoding="utf-8") as file:
        return json.load(file, object_hook=lambda d: Movie(**d))


def write_reviews(reviews: list[Review], path: str, file_name: str = "reviews",
                  extension: str = ".json", pretty: bool = True) -> None:
    file_name = file_name if file_name is not None else "reviews"
    extension = extension if extension is not None else ".json"

    with open(os.path.join(path, file_name + extension), "w", encoding="utf-8") as file:
        json.dump([review.__dict__ for review in reviews], file, indent=2 if pretty else None, ensure_ascii=False)


def read_reviews(path: str, file_name: str = "reviews", extension: str = ".json") -> list[Review]:
    file_name = file_name if file_name is not None else "reviews"
    extension = extension if extension is not None else ".json"

    with open(os.path.join(path, file_name + extension), "r", encoding="utf-8") as file:
        return json.load(file, object_hook=lambda d: Review(**d))


def read(entity_type: Type[object], path: str, file_name: str = None, extension: str = None) -> list[object]:
    if entity_type == Person:
        return read_people(path, file_name=file_name, extension=extension)
    elif entity_type == Movie:
        return read_movies(path, file_name=file_name, extension=extension)
    elif entity_type == Review:
        return read_reviews(path, file_name=file_name, extension=extension)
    else:
        raise RuntimeError("Unknown type of entity")


def write(entities: list[object], path: str, file_name: str = None,
          extension: str = None, pretty: bool = True) -> None:
    if isinstance(entities[0], Person):
        return write_people([cast(Person, e) for e in entities], path, file_name=file_name,
                            extension=extension, pretty=pretty)
    elif isinstance(entities[0], Movie):
        return write_movies([cast(Movie, e) for e in entities], path, file_name=file_name,
                            extension=extension, pretty=pretty)
    elif isinstance(entities[0], Review):
        return write_reviews([cast(Review, e) for e in entities], path, file_name=file_name,
                             extension=extension, pretty=pretty)
    else:
        raise RuntimeError("Unknown type of entity")