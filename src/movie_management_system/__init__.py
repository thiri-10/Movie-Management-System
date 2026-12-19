from movie_management_system import catalog as c
from movie_management_system import cli
from movie_management_system import storage as s


def main() -> None:
    storage = s.MovieStorage("./data/movies.csv")
    movies = storage.load()
    catalog = c.transform_catalog(movies)

    print("Hello from movie-management-system!")
    control = cli.MovieCLI(catalog, storage)
    control.run()
