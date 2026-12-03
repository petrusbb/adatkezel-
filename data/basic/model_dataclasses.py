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

