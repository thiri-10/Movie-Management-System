from rich.console import Console
from rich.table import Table


class MovieCLI:
    def __init__(self, catalog, storage):
        self.catalog = catalog
        self.storage = storage
        self.console = Console()

    def _save_to_disk(self):
        if self.storage:
            self.storage.save(self.catalog.save())

    def show_movies(self, movies):

        if hasattr(movies, "to_dicts"):
            movies = movies.to_dicts()

        if not movies:
            self.console.print("No movies found.")
            return

        table = Table(title="Movies")
        table.add_column("ID", style="cyan")
        table.add_column("Title", style="bold")
        table.add_column("Year", style="green")
        table.add_column("Genres", style="magenta")
        table.add_column("Runtime", style="blue")
        table.add_column("Director", style="yellow")
        table.add_column("Vote_average", style="orange3")
        table.add_column("Vote_count", style="grey50")
        table.add_column("Description", style="green")
        table.add_column("Budget", style="blue")
        table.add_column("Box_office", style="orange3")

        for m in movies[:15]:
            table.add_row(
                str(m["id"]),
                str(m["title"]),
                str(m["year"]),
                str(m["genres"]),
                str(m["runtime"]),
                str(m["director"]),
                str(m["vote_average"]),
                str(m["vote_count"]),
                str(m["description"]),
                str(m["budget"]),
                str(m["box_office"]),
            )

        self.console.print(table)

        if len(movies) > 15:
            self.console.print("[dim]Showing first 15 movies. [/dim]")

    def _ask_int(self, prompt):
        while True:
            try:
                return int(input(prompt).strip())
            except ValueError:
                self.console.print("[red]Please enter a valid integer.[/red]")

    def _ask_float(self, prompt):
        while True:
            try:
                value = float(input(prompt).strip())
                if 0 <= value <= 10:
                    return value
                self.console.print("[red]Please enter a number between 0 and 10.[/red]")
            except ValueError:
                self.console.print("[red]Please enter a valid number.[/red]")

    def _ask_text(self, prompt):
        while True:
            value = input(prompt).strip()
            if value:
                return value
            self.console.print("[red]This field cannot be empty.[/red]")

    def _ask_movie_fields(self):
        return {
            "title": self._ask_text("Title: "),
            "year": self._ask_int("Year: "),
            "genres": self._ask_text("Genres:"),
            "runtime": self._ask_int("Runtime (mins): "),
            "director": self._ask_text("Director: "),
            "vote_average": self._ask_float("Vote Average (0-10): "),
            "vote_count": self._ask_int("Vote Count: "),
            "description": self._ask_text("Description: "),
            "budget": self._ask_int("Budget: "),
            "box_office": self._ask_int("Box Office: "),
        }

    def add_movie(self):
        try:
            movie = self._ask_movie_fields()
            self.catalog.add_movie(movie)
            self._save_to_disk()
            self.console.print(f"[green]Added '{movie['title']}'! [/green]")
        except ValueError as e:
            self.console.print(f"[red]Error: {e} [/red]")

    def edit_movie(self):
        try:
            movie_id = self._ask_int("Movie ID to edit: ")
            movie = self._ask_movie_fields()
            movie["id"] = movie_id
            self.catalog.edit_movie(movie)
            self._save_to_disk()
            self.console.print(f"[green]Updated movie ID {movie_id}! [/green]")
        except ValueError as e:
            self.console.print(f"[red]Error: {e}[/red]")

    def remove_movie(self):
        try:
            movie_id = self._ask_int("Movie ID to remove: ")
            self.catalog.remove_movie(movie_id)
            self._save_to_disk()
            self.console.print(f"[green]Removed movie ID {movie_id}! [/green]")
        except ValueError as e:
            self.console.print(f"[red]Error: {e}[/red]")

    def search_movies(self):
        mode = input("Search by [1] Title or [2] ID: ").strip()
        try:
            if mode == "2":
                movie_id = self._ask_int("Enter ID: ")
                results = self.catalog.search_by_id(movie_id)
            else:
                title = input("Enter title: ").strip()
                results = self.catalog.search_by_title(title)
            self.show_movies(results)
        except ValueError as e:
            self.console.print(f"[red]Error: {e} [/red]")

    def sort_movies(self):
        print("Sort by: 1. ID, 2. Title, 3. Year, 4. Rating, 5. Box Office")
        pick = input("Choose (1-5): ").strip()
        order = input("Order (asc/des): ").strip()

        try:
            if pick == "1":
                results = self.catalog.sort_by_id(order)
            elif pick == "2":
                results = self.catalog.sort_by_title(order)
            elif pick == "3":
                results = self.catalog.sort_by_year(order)
            elif pick == "4":
                results = self.catalog.sort_by_vote_average(order)
            elif pick == "5":
                results = self.catalog.sort_by_box_office(order)
            else:
                self.console.print("[red]Invalid sort option. [/red]")
                return
            self.show_movies(results)

        except ValueError as e:
            self.console.print(f"[red]Error: {e}[/red]")

    def run(self):
        while True:
            self.console.print("\n [bold blue] === Movie Manager === [/bold blue]")
            print(
                "1. View Movies \n"
                "2. Add Movie \n"
                "3. Edit Movie \n"
                "4. Remove Movie \n"
                "5. Search Movie \n"
                "6. Sort Movies \n"
                "0. Exit"
            )
            choice = input("Choose (0-6): ").strip()

            if choice == "1":
                self.show_movies(self.catalog.save())
            elif choice == "2":
                self.add_movie()
            elif choice == "3":
                self.edit_movie()
            elif choice == "4":
                self.remove_movie()
            elif choice == "5":
                self.search_movies()
            elif choice == "6":
                self.sort_movies()
            elif choice == "0":
                self._save_to_disk()
                self.console.print("[green]Saved. Bye![/green]")
                break
            else:
                self.console.print("[red]Invalid choice. [/red]")
