from rich.console import Console
from rich.table import Table

class MovieCLI:
    def __init__ (self, catalog, storage):
        self.catalog = catalog
        self.storage = storage
        self.console = Console() # this because every f in the class can use it for colors

    def show_movies (self, movies):
        if not movies: 
            self.console.print ("[yellow] No movies found. [/yellow]")
            return

        table = Table (title = "Movies")
        table.add_column ("ID", style = "cyan")
        table.add_column ("Title", style = "bold")
        table.add_column ("Genre", style = "magenta")
        table.add_column ("Oscars", style = "yellow")

        for m in movies [:15]:
            table.add_row (str (m["ID"]), m["Title"], m["Genre"], str (m["Oscar Wins"]))

        self.console.print (table)

    def add_movie (self):
        title = input ("Title: ") .strip()
        genre = input ("Genre: ") .strip()
        try:
            oscars = int (input ("Oscar wins: ") .strip ())
            movie = self.catalog.add_movie (title = title, genre = genre, oscar_wins = oscars)
            self.storage.save (self.catalog.list_movies())
        except ValueError as e:
            self.console.print (f" [red] Error: {e} [red]")

    def delete_movie (self):
        try:
            movie_id = int (input ("Movie ID to delete: ") .strip())
            deleted = self.catalog.delete_movie (movie_id)
            self.storage.save (self.catalog.list_movies())
            self.console.print (f"[green] Deleted '{deleted ['Title']}' ![/green]")

        except ValueError as e:
            self.console.print (f" [red] Error: {e} [/red]")

    def run (self):
        while True:
            self.console.print ("\n [bold blue] === Movie Manager === [/bold blue]")
            print ("1. View Movies \n2. Add Movie \n3. Search Title \n4. Delete Movie \n0. Exit")
            choice = input ("Choose (0-4): ").strip()

            if choice == "1":
                self.show_movies (self.catalog.list_movies())
            elif choice == "2":
                self.add_movie()
            elif choice == "3":
                keyword = input ("Search title: ") . strip()
                self.show_movies (self.catalog.search_by_title (keyword))
            elif choice == "4":
                self.delete_movie()
            elif choice == "0":
                self.storage.save (self.catalog.list_movies())
                self.console.print ("[green]Saved. Bye! [/green]")
                break
            else:
                self.console.print ("[red]Invalid choice. [/red]")
