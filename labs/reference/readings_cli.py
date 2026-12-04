"""Expose a calculation as a Typer command."""

import typer

app = typer.Typer()


@app.command()
def total(first: int, second: int) -> None:
    """Print the total of two readings."""
    typer.echo(first + second)


@app.command()
def unit() -> None:
    """Print the unit."""
    typer.echo("litres")


if __name__ == "__main__":
    app()
