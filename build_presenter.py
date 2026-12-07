"""Combine the slides and notes for Pympress's separate-notes mode."""

from pathlib import Path

from pypdf import PdfReader, PdfWriter, Transformation


def main():
    """Append one resized notes page per slide, keeping slide links intact."""
    presenter_dir = Path(__file__).resolve().parent / "build" / "presenter"
    slides = PdfReader(presenter_dir / "SuperFlex_talk.pdf")
    notes = PdfReader(presenter_dir / "notes" / "texput.pdf")
    if len(slides.pages) != len(notes.pages):
        raise SystemExit("The slide and notes PDFs must have the same number of pages.")

    combined = PdfWriter()
    combined.append(slides)
    combined.append(notes)
    for page in combined.pages[len(slides.pages):]:
        width = float(page.mediabox.width)
        height = float(page.mediabox.height)
        notes_height = width * 3 / 4
        page.add_transformation(Transformation().translate(ty=notes_height - height - 12))
        page.mediabox.upper_right = (width, notes_height)

    output = presenter_dir / "SuperFlex_presenter.pdf"
    combined.write(output)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
