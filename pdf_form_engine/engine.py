import fitz
from pdf_form_engine.schema import load_schema, FIELD_TYPE_MAP


def apply_schema(input_pdf, schema_path, output_pdf):
    doc = fitz.open(input_pdf)
    schema = load_schema(schema_path)

    for field in schema["fields"]:
        page = doc[field["page"]]

        rect = fitz.Rect(
            field["x"],
            field["y"],
            field["x"] + field["width"],
            field["y"] + field["height"]
        )

        widget = page.new_widget(
            rect,
            field_name=field["name"],
            field_type=FIELD_TYPE_MAP[field["type"]],
        )

        if field.get("required"):
            widget.field_flags |= fitz.PDF_FIELD_IS_REQUIRED

        widget.update()

    doc.save(output_pdf)
    doc.close()
