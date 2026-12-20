import csv


class Movie:
    """Simple OOP model for one movie row from movies.csv."""

    def __init__(
        self,
        id: int,
        title: str,
        year: int | None = None,
        genres: str = "",
        runtime: int | None = None,
        director: str = "",
        vote_average: float | None = None,
        vote_count: int | None = None,
        imdb_rating: float | None = None,
        imdb_votes: int | None = None,
        description: str = "",
        original_language: str = "",
        budget: int | None = None,
        box_office: int | None = None,
        certification_us: str = "",
        imdb_id: str = "",
        poster_path: str = "",
    ) -> None:
        self.id = id
        self.title = title
        self.year = year
        self.genres = genres
        self.runtime = runtime
        self.director = director
        self.vote_average = vote_average
        self.vote_count = vote_count
        self.imdb_rating = imdb_rating
        self.imdb_votes = imdb_votes
        self.description = description
        self.original_language = original_language
        self.budget = budget
        self.box_office = box_office
        self.certification_us = certification_us
        self.imdb_id = imdb_id
        self.poster_path = poster_path

    def validate(self) -> bool:
        """Check data types and basic rules; prints column errors and returns True/False."""
        valid = True

        if not isinstance(self.title, str) or not self.title.strip():
            print("Validation error in column 'title': must be a non-empty string.")
            valid = False
        if (
            isinstance(self.year, bool)
            or not isinstance(self.year, int)
            or self.year <= 0
        ):
            print("Validation error in column 'year': must be a positive integer.")
            valid = False
        if not isinstance(self.genres, str):
            print("Validation error in column 'genres': must be a string.")
            valid = False
        if (
            isinstance(self.runtime, bool)
            or not isinstance(self.runtime, int)
            or self.runtime <= 0
        ):
            print("Validation error in column 'runtime': must be a positive integer.")
            valid = False
        if not isinstance(self.director, str):
            print("Validation error in column 'director': must be a string.")
            valid = False
        if isinstance(self.vote_average, bool) or not isinstance(
            self.vote_average, (int, float)
        ):
            print("Validation error in column 'vote_average': must be a number.")
            valid = False
        elif not (0.0 <= float(self.vote_average) <= 10.0):
            print(
                "Validation error in column 'vote_average': must be between 0.0 and 10.0."
            )
            valid = False
        if (
            isinstance(self.vote_count, bool)
            or not isinstance(self.vote_count, int)
            or self.vote_count < 0
        ):
            print(
                "Validation error in column 'vote_count': must be a non-negative integer."
            )
            valid = False
        if isinstance(self.imdb_rating, bool) or not isinstance(
            self.imdb_rating, (int, float, type(None))
        ):
            print("Validation error in column 'imdb_rating': must be a number.")
            valid = False
        elif not (self.imdb_rating is None):  # noqa: SIM102
            if not (0.0 <= float(self.imdb_rating) <= 10.0):
                print(
                    "Validation error in column 'imdb_rating': must be between 0.0 and 10.0."
                )
                valid = False
        if not isinstance(self.imdb_votes, (int, type(None))):  # noqa: SIM102
            if isinstance(self.imdb_votes, bool) or self.imdb_votes < 0:
                print(
                    "Validation error in column 'imdb_votes': must be a non-negative integer."
                )
                valid = False
        if not isinstance(self.description, str):
            print("Validation error in column 'description': must be a string.")
            valid = False
        if not isinstance(self.original_language, (str, type(None))):
            print(
                "Validation error in column 'original_language': must be a non-empty string."
            )
            valid = False
        if (
            isinstance(self.budget, bool)
            or not isinstance(self.budget, int)
            or self.budget < 0
        ):
            print(
                "Validation error in column 'budget': must be a non-negative integer."
            )
            valid = False
        if (
            isinstance(self.box_office, bool)
            or not isinstance(self.box_office, int)
            or self.box_office < 0
        ):
            print(
                "Validation error in column 'box_office': must be a non-negative integer."
            )
            valid = False
        if not isinstance(self.certification_us, (str, type(None))):
            print("Validation error in column 'certification_us': must be a string.")
            valid = False
        if not isinstance(self.imdb_id, (str, type(None))):
            print("Validation error in column 'imdb_id': must be a non-empty string.")
            valid = False
        if not isinstance(self.poster_path, (str, type(None))):
            print("Validation error in column 'poster_path': must be a string.")
            valid = False

        return valid

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "year": self.year,
            "genres": self.genres,
            "runtime": self.runtime,
            "director": self.director,
            "vote_average": self.vote_average,
            "vote_count": self.vote_count,
            "imdb_rating": self.imdb_rating,
            "imdb_votes": self.imdb_votes,
            "description": self.description,
            "original_language": self.original_language,
            "budget": self.budget,
            "box_office": self.box_office,
            "certification_us": self.certification_us,
            "imdb_id": self.imdb_id,
            "poster_path": self.poster_path,
        }


class MovieStorage:
    """Simple OOP storage class to load, validate, and save Movie objects."""

    COLUMNS = (
        "id",
        "title",
        "year",
        "genres",
        "runtime",
        "director",
        "vote_average",
        "vote_count",
        "imdb_rating",
        "imdb_votes",
        "description",
        "original_language",
        "budget",
        "box_office",
        "certification_us",
        "imdb_id",
        "poster_path",
    )

    def __init__(self, filepath: str) -> None:
        self.filepath = filepath

    def load(self) -> list[dict]:
        movies: list[dict] = []
        try:
            with open(self.filepath, mode="r", encoding="utf-8-sig", newline="") as f:
                reader = csv.DictReader(f)
                for row_num, row in enumerate(reader, start=1):
                    try:
                        movie = Movie(
                            id=row_num,
                            title=(row.get("title") or "").strip(),
                            year=int((row.get("year") or "").strip()),
                            genres=(row.get("genres") or "").strip(),
                            runtime=int((row.get("runtime") or "").strip()),
                            director=(row.get("director") or "").strip(),
                            vote_average=float((row.get("vote_average") or "").strip()),
                            vote_count=int((row.get("vote_count") or "").strip()),
                            # imdb_rating=float((row.get("imdb_rating") or "").strip()),
                            # imdb_votes=int((row.get("imdb_votes") or "").strip()),
                            description=(row.get("description") or "").strip(),
                            # original_language=(row.get("original_language") or "").strip(),
                            budget=int(float((row.get("budget") or "0").strip())),
                            box_office=int(float((row.get("box_office") or "0").strip())),
                            # certification_us=(row.get("certification_us") or "").strip(),
                            # imdb_id=(row.get("imdb_id") or "").strip(),
                            # poster_path=(row.get("poster_path") or "").strip(),
                        )
                        if movie.validate():
                            movies.append(movie.to_dict())
                        else:
                            print(
                                f"Skipped invalid movie at row {row_num}: {row.get('title')}"
                            )
                    except (ValueError, TypeError) as e:
                        print(f"Error reading row {row_num}: {e}")
        except FileNotFoundError:
            print(f"Error: File not found: {self.filepath}")
            return []
        return movies

    def save(self, movies) -> None:
        try:
            with open("./data/updated_movies.csv", mode="w", encoding="utf-8-sig", newline="") as f:
                # print(movies)
                writer = csv.DictWriter(f, fieldnames=self.COLUMNS)
                writer.writeheader()
                for idx, movie in enumerate(movies, start=1):
                    # print("ID ", idx)
                    # print("Movie", movie)
                    writer.writerow(
                        {
                            "id": idx,
                            "title": movie.get("title").strip(),
                            "year": movie.get("year"),
                            "genres": movie.get("genres").strip(),
                            "runtime": movie.get("runtime"),
                            "director": movie.get("director").strip(),
                            "vote_average": movie.get("vote_average"),
                            "vote_count": movie.get("vote_count"),
                            "imdb_rating": movie.get("imdb_rating"),
                            "imdb_votes": movie.get("imdb_votes"),
                            "description": movie.get("description").strip(),
                            "original_language": movie.get("original_language"),
                            "budget": movie.get("budget"),
                            "box_office": movie.get("box_office"),
                            "certification_us": movie.get("certification_us"),
                            "imdb_id": movie.get("imdb_id"),
                            "poster_path": movie.get("poster_path"),
                        }
                    )
        except FileNotFoundError:
            print("Error: File not found: ./data/updated_movies.csv")


# if __name__ == "__main__":
# this will be moved to main.py after combining code
# storage = MovieStorage("/data/samplemovies.csv")
# movies = storage.load()
# movie_dicts = [m.to_dict() for m in movies]
# print(movie_dicts)


# Testing outputs

# movie = movies[0]
# movie_dict = movie.to_dict()
# print(movie_dict["ID"])

# movie = movies[100]
# movie_dict = movie.to_dict()
# print(movie_dict)


# print(movies) # this comes as class <list>
# print(type(movies))
