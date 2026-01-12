
import fitz
import json


def fill_pdf(input_pdf, data_json, output_pdf, flatten=False):
    doc = fitz.open(input_pdf)

    with open(data_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    for page in doc:
        widgets = page.widgets()
        if not widgets:
            continue

        for widget in widgets:
            name = widget.field_name
            if name in data:
                widget.field_value = str(data[name])
                widget.update()

    if flatten:
        for page in doc:
            page.delete_widgets()

    doc.save(output_pdf)
    doc.close()
