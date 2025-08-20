import click


@click.group()
def cli():
    """MechanicalMind AI - Dependency Management System"""
    pass


@cli.command()
@click.argument("path", default="./")
def scan(path):
    """Scan a project for dependency issues"""
    click.echo(f"Scanning project at {path}...")
    # Implementation will go here


@cli.command()
def version():
    """Show version information"""
    click.echo("MechanicalMind AI v4.0.0")


if __name__ == "__main__":
    cli()
