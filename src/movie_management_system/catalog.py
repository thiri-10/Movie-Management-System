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
        "box_office": pl.Int64,
    }
)


class transform_catalog:
    def __init__(self, movies_dataframe):

        movies_dataframe = pl.DataFrame(movies_dataframe)
        if movies_dataframe.is_empty() and movies_dataframe.width == 0:
            self.movies_dataframe = pl.DataFrame(schema=require_movie_schema)
            return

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

        updated_row = pl.DataFrame(data=movie, schema=require_movie_schema)

        if updated_row.drop_nulls().is_empty():
            raise ValueError("Movie fields cannot be null")

        if self.movies_dataframe.filter(pl.col("id") == movie["id"]).is_empty():
            raise ValueError("Movie not found")

        self.movies_dataframe = self.movies_dataframe.update(updated_row, on="id")

        # print(self.movies_dataframe.filter(pl.col("id") == movie["id"]))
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
        id_match_movies_dataframe = self.movies_dataframe.filter(
            pl.col(name="id") == id
        )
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

    def sort_by_id(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="id", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_title(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="title", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_year(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="year", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_box_office(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="box_office", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_budget(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="budget", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_runtime(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="runtime", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_vote_average(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="vote_average", descending=descending
        )

        return sorted_movies_dataframe

    def sort_by_vote_count(self, descending="asc"):

        if descending.lower() == "asc":
            descending = False
        elif descending.lower() == "des":
            descending = True
        else:
            raise ValueError("Invalid descending value. Please use 'ASC' or 'DES'.")

        sorted_movies_dataframe = self.movies_dataframe.sort(
            by="vote_count", descending=descending
        )

        return sorted_movies_dataframe
