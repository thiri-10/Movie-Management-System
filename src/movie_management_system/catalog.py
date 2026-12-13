import polars as pl

require_movie_schema = pl.Schema(
    {
        "id": pl.Int64,
        "title": pl.String,
        "year": pl.Int64,
        "genres": pl.String,
        "runtime": pl.Int64,
        "director": pl.String,
        "vote_average": pl.Float64,
        "vote_count": pl.Int64,
        "description": pl.String,
        "budget": pl.Int64,
        "box_office": pl.Int64
    })

sample_movies_dataframe = pl.read_csv(source="./data/sample_movies.csv")


class transform_catalog:
    def __init__(self, movies_dataframe=sample_movies_dataframe):

        if not isinstance(movies_dataframe, pl.DataFrame):
            movies_dataframe = pl.DataFrame(movies_dataframe)
        
        try:
            self.movies_dataframe = movies_dataframe.select(require_movie_schema.keys())

        except pl.exceptions.ColumnNotFoundError:
           raise ValueError("Column not found")

    def add_movie(self, movie):
        max_id = self.movies_dataframe["id"].max()
        next_id: int = max_id + 1 if isinstance(max_id, int) else 1
        movie["id"] = next_id
        new_row = pl.DataFrame(data=movie, schema=require_movie_schema)
        if new_row.drop_nulls().is_empty():
            raise ValueError("Movie fields cannot be null")


        self.movies_dataframe = pl.concat([self.movies_dataframe, new_row])

        return self.movies_dataframe


    def edit_movie(self, movie):

        updated_row = pl.DataFrame(data=movie,  schema=require_movie_schema)

        if updated_row.drop_nulls().is_empty():
            raise ValueError("Movie fields cannot be null")

        if self.movies_dataframe.filter(pl.col("id") == movie["id"]).is_empty():
            raise ValueError("Movie not found")

        self.movies_dataframe = self.movies_dataframe.update(updated_row, on="id")

        print(self.movies_dataframe.filter(pl.col("id") == movie["id"]))
        return self.movies_dataframe

    def remove_movie(self, id):

        removed_movies_dataframe = self.movies_dataframe.remove(pl.col("id") == id)

        if removed_movies_dataframe.height == self.movies_dataframe.height:
            raise ValueError("Movie not found")
        else:
            self.movies_dataframe = removed_movies_dataframe
            return removed_movies_dataframe
    
    def save(self):
        return self.movies_dataframe.to_dicts()

    def search_by_id(self, id):
        id_match_movies_dataframe = self.movies_dataframe.filter(pl.col(name="id") == id)
        if id_match_movies_dataframe.is_empty():
            raise ValueError("Movie not found")
        else:
            return id_match_movies_dataframe

    def search_by_title(self, title: str):

        padded_title = " " + title.lower() + " "
        match = " " + pl.col(name="title").str.to_lowercase() + " "
        is_match = match.str.contains(pattern=padded_title, literal=True)
        title_match_movies_dataframe = self.movies_dataframe.filter(is_match)

        if title_match_movies_dataframe.is_empty():
            raise ValueError("Movie not found")
        else:
            return title_match_movies_dataframe


    def sort_by_id(self, descending="aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="id", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_title(self, descending="aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe= self.movies_dataframe.sort(
            by="title", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_year(self, descending = "aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="year", descending=descending
        )

        return sorted_movies_dataframe
    
    def sort_by_box_office(self, descending = "aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="box_office", descending=descending
        )

        return sorted_movies_dataframe
    
    def sort_by_budget(self, descending = "aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="budget", descending=descending
        )

        return sorted_movies_dataframe
    
    def sort_by_runtime(self, descending = "aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="runtime", descending=descending
        )

        return sorted_movies_dataframe
    
    def sort_by_vote_average(self, descending = "aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="vote_average", descending=descending
        )

        return sorted_movies_dataframe
    
    def sort_by_vote_count(self, descending = "aes"):

        if descending.lower() == "aes":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'AES' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="vote_count", descending=descending
        )

        return sorted_movies_dataframe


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
    found = movies_catalog.add_movie(movie={'title': title, 'year': year, 'genres': genres, 'runtime': runtime, 'director': director, 'vote_average': vote_average, 'vote_count': vote_count, 'description': description, 'budget': budget, 'box_office': box_office})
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
    found = movies_catalog.edit_movie(movie={'id':id, 'title': title, 'year': year, 'genres': genres, 'runtime': runtime, 'director': director, 'vote_average': vote_average, 'vote_count': vote_count, 'description': description, 'budget': budget, 'box_office': box_office})
    print(found)

    print("##" * 30)
    print("SEARCH BY TITLE")
    print("##" * 30)
    # Find by title
    title = input("Enter movie title: ")
    found = movies_catalog.search_by_title(title=title)
    print(found)

    print("##" * 30)
    print("SEARCH BY ID")
    print("##" * 30)
    # Find by id
    id = int(input("Enter movie ID: "))
    found = movies_catalog.search_by_id(id=id)
    print(found)

    print("##" * 30)
    print("SORT BY ID")
    print("##" * 30)
    # Sort by id
    id = input("Sort by ID (AES/DES): ")
    found = movies_catalog.sort_by_id(descending=id)
    print(found)

    print("##" * 30)
    print("SORT BY YEAR")
    print("##" * 30)
    # Sort by Title
    year = input("Sort by Year (AES/DES): ")
    found = movies_catalog.sort_by_year(descending=year)
    print(found)

    print("##" * 30)
    print("SORT BY BOX OFFICE")
    print("##" * 30)
    # Sort by box office
    box_office = input("Sort by Box Office (AES/DES): ")
    found = movies_catalog.sort_by_box_office(descending=box_office)
    print(found)

    print("##" * 30)
    print("SORT BY BUDGET")
    print("##" * 30)
    # Sort by budget
    budget = input("Sort by Budget (AES/DES): ")
    found = movies_catalog.sort_by_budget(descending=budget)
    print(found)

    print("##" * 30)
    print("SORT BY RUNTIME")
    print("##" * 30)
    # Sort by runtime
    runtime = input("Sort by Runtime (AES/DES): ")
    found = movies_catalog.sort_by_runtime(descending=runtime)
    print(found)

    print("##" * 30)
    print("SORT BY VOTE AVERAGE")
    print("##" * 30)
    # Sort by vote average
    vote_average = input("Sort by Vote Average (AES/DES): ")
    found = movies_catalog.sort_by_vote_average(descending=vote_average)
    print(found)

    print("##" * 30)
    print("SORT BY VOTE COUNT")
    print("##" * 30)
    # Sort by vote count
    vote_count = input("Sort by Vote Count (AES/DES): ")
    found = movies_catalog.sort_by_vote_count(descending=vote_count)
    print(found)

if __name__ == "__main__":
    # Create movies_catalog object
    movies_catalog = transform_catalog(movies_dataframe=sample_movies_dataframe)
    print(sample_movies_dataframe)

    test(movies_catalog)

