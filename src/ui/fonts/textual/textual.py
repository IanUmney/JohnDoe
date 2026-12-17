from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer, Static, Button

class JohnDoeApp(App):
    """A Textual app for generating John Doe profiles."""

    CSS_PATH = "styles.css"  # Optional: Add a CSS file for styling

    def compose(self) -> ComposeResult:
        """Create the layout of the app."""
        yield Header()
        yield Footer()
        yield Vertical(
            Static("John Doe Profile Generator", id="title"),
            Horizontal(
                Button("Generate Profiles", id="generate"),
                Button("Save to JSON", id="save_json"),
                Button("Save to CSV", id="save_csv"),
                Input(placeholder="Enter number of profiles", id="profile_count"),
            ),
            Log(id="output", highlight=True),  # Removed 'wrap' argument
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        button_id = event.button.id
        output = self.query_one(Log)  # Updated to use Log
        input_box = self.query_one(Input)
        count = input_box.value or "1"

        try:
            count = int(count)
        except ValueError:
            output.write("[red]Invalid number of profiles. Please enter a valid number.[/red]")
            return

        jd = JohnDoe()

        if button_id == "generate":
            profiles = jd.generate(count)
            output.clear()
            for profile in profiles:
                output.write(json.dumps(profile, indent=4))
        elif button_id == "save_json":
            if not jd.profiles:
                output.write("[red]No profiles to save. Generate profiles first.[/red]")
            else:
                file_name = jd.save_to_json()
                output.write(f"[green]Profiles saved to JSON: {file_name}[/green]")
        elif button_id == "save_csv":
            if not jd.profiles:
                output.write("[red]No profiles to save. Generate profiles first.[/red]")
            else:
                file_name = jd.save_to_csv()
                output.write(f"[green]Profiles saved to CSV: {file_name}[/green]")
