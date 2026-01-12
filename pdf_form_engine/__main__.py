import click
from pdf_form_engine.engine import apply_schema
from pdf_form_engine.fill import fill_pdf


@click.group()
def cli():
    """PDF Form Engine"""
    pass


@cli.command()
@click.option("--input", required=True, help="Input PDF")
@click.option("--schema", required=True, help="Schema JSON")
@click.option("--output", required=True, help="Output PDF")
def apply(input, schema, output):
    """Apply schema and create fillable PDF"""
    apply_schema(input, schema, output)
    click.echo("✔ Fillable PDF created")


@cli.command()
@click.option("--input", required=True, help="Fillable PDF")
@click.option("--data", required=True, help="Data JSON")
@click.option("--output", required=True, help="Filled PDF")
@click.option("--flatten", is_flag=True)
def fill(input, data, output, flatten):
    """Fill a PDF with data"""
    fill_pdf(input, data, output, flatten)
    click.echo("✔ PDF filled successfully")


if __name__ == "__main__":
    cli()
