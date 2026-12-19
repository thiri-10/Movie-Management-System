from rich.console import Console
from rich.table import Table

class MovieCLI:
    def __init__ (self, catalog, storage):
        self.catalog = catalog
        self.storage = storage
        self.console = Console() 

    def _save_to_disk (self):
        if self.storage:
            self.storage.save (self.catalog.save())

    def show_movies (self, movies):

        if hasattr (movies, "to_dicts"): 
                movies = movies.to_dicts ()

        if not movies: 
            self.console.print ("No movies found.")
            return

        table = Table (title = "Movies")
        table.add_column ("ID", style = "cyan")
        table.add_column ("Title", style = "bold")
        table.add_column ("Year", style = "green")
        table.add_column ("Genres", style = "magenta")
        table.add_column ("Runtime", style = "blue")
        table.add_column ("Director", style = "yellow")
        table.add_column ("Vote_average", style = "brown")
        table.add_column ("Vote_count", style = "grey")
        table.add_column ("Description", style = "green")
        table.add_column ("Budget", style = "blue")
        table.add_column ("Box_office", style = "brown")

        for m in movies [:15]:
            table.add_row (str (m["ID"]), 
                           str (m["Title"]), 
                           str (m["Year"]), 
                           str (m["Genres"]),
                           float (m["Runtime"]),
                           str (m["Director"]),
                           int (m["Vote_average"]),
                           int (m["Vote_count"]),
                           str (m["Description"]),
                           float (m["Budget"]),
                           int (m["Box_office"]))

        self.console.print (table)

        if len(movies) > 15:
            self.console.print ("[dim]Showing first 15 movies. [/dim]")

    def _ask_movie_fields (self):
        return {
            "title": input ("Title: ") .strip(),
            "year": input ("Year: ") .strip(),
            "genres": input ("Genres:")  . strip(),
            "runtime": float (input ("Runtime (mins): ") .strip()),
            "director": input ("Director: ") .strip(),
            "vote_average": int (input ("Vote Average (0-10): ") .strip()),
            "vote_count": int (input ("Vote Count: ") .strip()),
            "description": input ("Description: ") .strip(),
            "budget": int (input ("Budget: ") .strip()),
            "box_office": int (input ("Box Office: ") .strip())
        }
    def add_movie (self):
        try:
            movie = self._ask_movie_fields()
            self.catalog.add_movie(movie)
            self._save_to_disk()
            self.console.print (f"[green]Added '{movie['title']}'! [/green]")
        except ValueError as e:
            self.console.print (f"[red]Error: {e} [/red]")

    def edit_movie (self):
        try:

            movie_id = int(input ("Movie ID to edit: ") .strip())
            movie = self._ask_movie_fields()
            movie["id"] = movie_id
            self.catalog.edit_movie (movie)
            self._save_to_disk ()
            self.console.print (f"[green]Updated movie ID {movie_id}! [/green]")
        except ValueError as e:
            self.console.print (f"[red]Error: {e}[/red]")
    
    def remove_movie (self):
        try:
            movie_id = int (input ("Movie ID to remove: ") .strip())
            self.catalog.remove_movie (movie_id)
            self._save_to_disk ()
            self.console.print (f"[grenn]Removed movie ID {movie_id}! [/green]")
        except ValueError as e:
            self.console.print (f"[red]Error: {e}[/red]")

    def search_movies (self):
        mode = input ("Search by [1] Title or [2] ID: ") .strip ()
        try:
            if mode == "2":
                movie_id = int (input ("Enter ID: ") .strip ())
                results = self.catalog.search_by_id (movie_id)
            else:
                title = input ("Enter title: ") .strip()
                results = self.catalog.search_by_title (title)
            self.show_movies (results)
        except ValueError as e:
            self.console.print (f"[red]Error: {e} [/red]")

    def sort_movies (self):
        print ("Sort by: 1. ID, 2. Title, 3. Year, 4. Rating, 5, Box Office")
        pick = input ("Choose (1-5): ") .strip()
        order = input ("Order (aes/des): ") .strip()

        try: 
            if pick == "1":
                results = self.catalog.sort_by_id (order)
            elif pick == "2":
                results = self.catalog.sort_by_title (order)
            elif pick == "3":
                results = self.catalog.sort_by_year (order)
            elif pick == "4":
                results = self.catalog.sort_by_vote_average (order)
            elif pick == "5":
                results = self.catalog.sort_by_box_office (order)
            else:
                self.console.print ("[red]Invalid sort option. [/red]")
                return
            self.show_movies(results)

        except ValueError as e:
            self.console.print (f"[red]Error: [/red]")
    
    def run (self):
        while True:
            self.console.print ("\n [bold blue] === Movie Manager === [/bold blue]")
            print ("1. View Movies \n"
                   "2. Add Movie \n"
                   "3. Edit Title \n"
                   "4. Remove Movie \n"
                   "5. Search Movie \n"
                   "6. Sort Movies \n"
                   "0. Exit")
            choice = input ("Choose (0-6): ").strip()

            if choice == "1":
                self.show_movies (self.catalog.save())
            elif choice == "2":
                self.add_movie()
            elif choice == "3":
                self.edit_movie()
            elif choice == "4":
                self.remove_movie()
            elif choice == "5":
                self.search_movies ()
            elif choice == "6":
                self.sort_movies ()
            elif choice == "0":
                self._save_to_disk ()
                self.console.print ("[green]Saved. Bye![/green]")
                break
            else:
                self.console.print ("[red]Invalid choice. [/red]")
