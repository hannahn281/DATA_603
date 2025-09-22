"""Script extracts text from Harry Potter pdf."""

import fitz


def clean_pdf_text(text):
    """Replace PDF-specific symbols with plain text symbols."""
    common_unicode_characters = {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u2026": "...",
        "\u00a0": " ",
        "\ufb01": "fi",
        "\ufb02": "fl",
    }
    for k, v in common_unicode_characters.items():
        text = text.replace(k, v)
    return text


def extract_page_text(document_path: str, start_page: str, file_name: str):
    """Extract text from 10 pages and save to file."""
    doc = fitz.open(document_path)
    start_page = start_page + 1 
    end_page = start_page + 10

    pages = []
    for i in range(start_page, end_page):
        page = doc[i]

        text = clean_pdf_text(page.get_text("text"))

        print(f"Extracting text from page {i}...")
        pages.append(text)

    with open(file_name, "w") as file:
        file.writelines(pages)
    print(f"Saved extracted text as {file_name}.\n")


if __name__ == "__main__":
    harry_potter_pdf_path = "data_603_harrypotter.pdf"

    # create file1.txt
    extract_page_text(harry_potter_pdf_path, 2422, "file1.txt") # 6th Harry Potter Book, 13th page

    # create file2.txt
    extract_page_text(harry_potter_pdf_path, 102, "file2.txt") # Birth year 2002 with a 1 in front.
