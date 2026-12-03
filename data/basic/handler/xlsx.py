from typing import Type, cast

import openpyxl
from openpyxl.workbook import Workbook

from data.basic.model_dataclasses import Person, Movie, Review


def write_people(people: list[Person], workbook: Workbook,
                 sheet_name: str = "people", heading: bool = True) -> None:
    sheet = workbook.create_sheet(sheet_name if sheet_name is not None else "people")

    if heading:
        column_names = ["id", "name", "age", "male"]
        for col in range(len(column_names)):
            sheet.cell(row=1, column=col + 1, value=column_names[col])

    offset = 2 if heading else 1
    for row in range(len(people)):
        sheet.cell(row=row + offset, column=1, value=people[row].id)
        sheet.cell(row=row + offset, column=2, value=people[row].name)
        sheet.cell(row=row + offset, column=3, value=people[row].age)
        sheet.cell(row=row + offset, column=4, value=people[row].male)


def read_people(workbook: Workbook, sheet_name: str = "people", heading: bool = True) -> list[Person]:
    sheet = workbook[sheet_name if sheet_name is not None else "people"]
    people = []

    row = 2 if heading else 1
    while True:
        cell = sheet.cell(row=row, column=1)
        if cell.value is None:
            break

        people.append(Person(
            sheet.cell(row=row, column=1).value,
            sheet.cell(row=row, column=2).value,
            int(sheet.cell(row=row, column=3).value),
            bool(sheet.cell(row=row, column=4).value),
        ))
        row += 1

    return people


def write_movies(movies: list[Movie], workbook: Workbook,
                 sheet_name: str = "movies", heading: bool = True) -> None:
    sheet = workbook.create_sheet(sheet_name if sheet_name is not None else "movies")

    if heading:
        column_names = ["movie_id", "title", "genre", "release_year", "duration_min"]
        for col in range(len(column_names)):
            sheet.cell(row=1, column=col + 1, value=column_names[col])

    offset = 2 if heading else 1
    for row in range(len(movies)):
        sheet.cell(row=row + offset, column=1, value=movies[row].movie_id)
        sheet.cell(row=row + offset, column=2, value=movies[row].title)
        sheet.cell(row=row + offset, column=3, value=movies[row].genre)
        sheet.cell(row=row + offset, column=4, value=movies[row].release_year)
        sheet.cell(row=row + offset, column=5, value=movies[row].duration_min)


def read_movies(workbook: Workbook, sheet_name: str = "movies", heading: bool = True) -> list[Movie]:
    sheet = workbook[sheet_name if sheet_name is not None else "movies"]
    movies = []

    row = 2 if heading else 1
    while True:
        cell = sheet.cell(row=row, column=1)
        if cell.value is None:
            break

        movies.append(Movie(
            sheet.cell(row=row, column=1).value,
            sheet.cell(row=row, column=2).value,
            sheet.cell(row=row, column=3).value,
            int(sheet.cell(row=row, column=4).value),
            int(sheet.cell(row=row, column=5).value),
        ))
        row += 1

    return movies


def write_reviews(reviews: list[Review], workbook: Workbook,
                  sheet_name: str = "reviews", heading: bool = True) -> None:
    sheet = workbook.create_sheet(sheet_name if sheet_name is not None else "reviews")

    if heading:
        column_names = ["review_id", "person_id", "movie_id", "rating", "recommended"]
        for col in range(len(column_names)):
            sheet.cell(row=1, column=col + 1, value=column_names[col])

    offset = 2 if heading else 1
    for row in range(len(reviews)):
        sheet.cell(row=row + offset, column=1, value=reviews[row].review_id)
        sheet.cell(row=row + offset, column=2, value=reviews[row].person_id)
        sheet.cell(row=row + offset, column=3, value=reviews[row].movie_id)
        sheet.cell(row=row + offset, column=4, value=reviews[row].rating)
        sheet.cell(row=row + offset, column=5, value=reviews[row].recommended)


def read_reviews(workbook: Workbook, sheet_name: str = "reviews", heading: bool = True) -> list[Review]:
    sheet = workbook[sheet_name if sheet_name is not None else "reviews"]
    reviews = []

    row = 2 if heading else 1
    while True:
        cell = sheet.cell(row=row, column=1)
        if cell.value is None:
            break

        reviews.append(Review(
            sheet.cell(row=row, column=1).value,
            sheet.cell(row=row, column=2).value,
            sheet.cell(row=row, column=3).value,
            int(sheet.cell(row=row, column=4).value),
            bool(sheet.cell(row=row, column=5).value),
        ))
        row += 1

    return reviews


def read(entity_type: Type[object], workbook: openpyxl.Workbook,
         sheet_name: str = None, heading: bool = True) -> list[object]:
    if entity_type == Person:
        return read_people(workbook, sheet_name=sheet_name, heading=heading)
    elif entity_type == Movie:
        return read_movies(workbook, sheet_name=sheet_name, heading=heading)
    elif entity_type == Review:
        return read_reviews(workbook, sheet_name=sheet_name, heading=heading)
    else:
        raise RuntimeError("Unknown type of entity")


def write(entities: list[object], workbook: openpyxl.Workbook,
          sheet_name: str = None, heading: bool = True) -> None:
    if isinstance(entities[0], Person):
        return write_people([cast(Person, e) for e in entities], workbook, sheet_name=sheet_name, heading=heading)
    elif isinstance(entities[0], Movie):
        return write_movies([cast(Movie, e) for e in entities], workbook, sheet_name=sheet_name, heading=heading)
    elif isinstance(entities[0], Review):
        return write_reviews([cast(Review, e) for e in entities], workbook, sheet_name=sheet_name, heading=heading)
    else:
        raise RuntimeError("Unknown type of entity")