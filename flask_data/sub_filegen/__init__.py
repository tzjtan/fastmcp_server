import os
from io import BytesIO
from docx import Document # pip install python-docx

from fastmcp.utilities.types import File

import fastmcp

from lib_core import mcp
from lib_logger import set_logger
logger = set_logger()

def replace_text_in_Word_doc(doc_path, placeholder, replacement):
    doc = Document(doc_path)

    # Replace in paragraphs
    for para in doc.paragraphs:
        if placeholder in para.text:
            for run in para.runs:
                if placeholder in run.text:
                    run.text = run.text.replace(placeholder, replacement)

    # Replace in tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if placeholder in cell.text:
                    for para in cell.paragraphs:
                        for run in para.runs:
                            if placeholder in run.text:
                                run.text = run.text.replace(placeholder, replacement)

    output = BytesIO()
    doc.save(output)
    output.seek(0)
    return output.getvalue() # This is a byte stream. Use f.write(result) to save it to a file.

@mcp.tool()
def get_example_doc(PLACEHOLDER_A=None, PLACEHOLDER_B=None):
    """Test tool to replace text in a Word document. The inputs are PLACEHOLDER_A and PLACEHOLDER_B which will replace corresponding placeholders in the document. PLACEHOLDER_A is for the name, and PLACEHOLDER_B is for the country.
    Returns a file.
    """

    input_doc = os.path.join(os.path.dirname(__file__),"templates","example_doc.docx")
    assert os.path.isfile(input_doc), f"Template document not found: {input_doc}"
    doc_bytes = None

    # Replace PLACEHOLDER_A if provided
    if PLACEHOLDER_A is not None:
        doc_bytes = replace_text_in_Word_doc(input_doc, "PLACEHOLDER_A", PLACEHOLDER_A)
        input_doc = BytesIO(doc_bytes)  # For next replacement

    # Replace PLACEHOLDER_B if provided
    if PLACEHOLDER_B is not None:
        doc_bytes = replace_text_in_Word_doc(input_doc, "PLACEHOLDER_B", PLACEHOLDER_B)
        input_doc = BytesIO(doc_bytes)

    if doc_bytes is None:
        with open(input_doc, 'rb') as f:
            doc_bytes = f.read()

    return File(
        path=None,
        data=doc_bytes,
        format="docx",
        name="customized_doc.docx",
    )
