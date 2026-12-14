import movie_management_system.catalog as c
import movie_management_system.storage as s

storage = s.MovieStorage("./data/sample_movies.csv")

movies = storage.load()

catalog = c.transform_catalog(movies_dataframe=movies)


def test(movies_catalog):

    print("ADD MOVIE")
    # Add Movie
    title = input("Enter movie title: ")
    year = int(input("Enter movie year: "))
    genres = input("Enter movie genres: ")
    runtime = int(input("Enter movie runtime: "))
    director = input("Enter movie director: ")
    vote_average = float(input("Enter movie vote average: "))
    vote_count = int(input("Enter movie vote count: "))
    description = input("Enter movie description: ")
    budget = int(input("Enter movie budget: "))
    box_office = int(input("Enter movie box office: "))
    found = movies_catalog.add_movie(
        movie={
            "title": title,
            "year": year,
            "genres": genres,
            "runtime": runtime,
            "director": director,
            "vote_average": vote_average,
            "vote_count": vote_count,
            "description": description,
            "budget": budget,
            "box_office": box_office,
        }
    )
    print(found)

    print("##" * 30)
    print("REMOVE MOVIE")
    print("##" * 30)

    # Remove Movie
    id = int(input("Enter movie ID: "))
    found = movies_catalog.remove_movie(id=id)
    print(found)

    print("##" * 30)
    print("EDIT MOVIE")
    print("##" * 30)

    # Edit Movie
    id = int(input("Enter movie ID: "))
    title = input("Enter movie title: ")
    year = int(input("Enter movie year: "))
    genres = input("Enter movie genres: ")
    runtime = int(input("Enter movie runtime: "))
    director = input("Enter movie director: ")
    vote_average = float(input("Enter movie vote average: "))
    vote_count = int(input("Enter movie vote count: "))
    description = input("Enter movie description: ")
    budget = int(input("Enter movie budget: "))
    box_office = int(input("Enter movie box office: "))
    found = movies_catalog.edit_movie(
        movie={
            "id": id,
            "title": title,
            "year": year,
            "genres": genres,
            "runtime": runtime,
            "director": director,
            "vote_average": vote_average,
            "vote_count": vote_count,
            "description": description,
            "budget": budget,
            "box_office": box_office,
        }
    )
    print(found)

    # Save
    storage.save(movies_catalog.save())
    print("##" * 30)
    print("SAVED")
    print("##" * 30)


test(catalog)
