import sys
import os
from agent import run_ingest

BASE_DIR = os.path.dirname(__file__)
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

# File types that need parsing via LiteParse
PARSEABLE_EXTENSIONS = {".pdf", ".docx", ".xlsx", ".pptx", ".png", ".jpg", ".jpeg", ".tiff"}


def parse_to_markdown(filepath: str) -> str:
    """Parse any supported file to markdown text using LiteParse."""
    from liteparse import LiteParse
    parser = LiteParse()
    print(f">>> Parsing {filepath} with LiteParse...")
    result = parser.parse(filepath, ocr_enabled=False)
    return result.text


def prepare_file(filename: str) -> str:
    """
    Takes any file from data/raw/, parses it if needed, saves as .md in data/raw/.
    Returns the .md filename ready for the agent to ingest.
    """
    raw_path = os.path.join(RAW_DIR, filename)
    name, ext = os.path.splitext(filename)

    # If already markdown or text, use as-is
    if ext.lower() in (".md", ".txt"):
        print(f">>> File is already text: {filename}")
        return filename

    # If parseable, convert to markdown
    if ext.lower() in PARSEABLE_EXTENSIONS:
        md_filename = name + ".md"
        md_path = os.path.join(RAW_DIR, md_filename)

        if os.path.exists(md_path):
            print(f">>> Parsed version already exists: {md_filename}")
            return md_filename

        md_text = parse_to_markdown(raw_path)

        with open(md_path, "w", encoding="utf-8") as f:
            f.write(md_text)

        print(f">>> Saved parsed markdown to data/raw/{md_filename}")
        return md_filename

    print(f"Warning: Unsupported file type '{ext}'. Passing to agent as-is.")
    return filename


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <filename>")
        print("Example: python main.py report.pdf")
        print("\nMake sure the file is inside the data/raw/ folder.")
        sys.exit(1)

    filename = sys.argv[1]

    # Verify file exists in data/raw/
    if not os.path.exists(os.path.join(RAW_DIR, filename)):
        print(f"Error: File not found at data/raw/{filename}")
        sys.exit(1)

    # Step 1 — parse to markdown if needed
    md_filename = prepare_file(filename)
    was_converted = md_filename != filename

    # Step 2 — delete the original PDF/DOCX/image now that we have the .md
    if was_converted:
        original_path = os.path.join(RAW_DIR, filename)
        if os.path.exists(original_path):
            os.remove(original_path)
            print(f">>> Deleted original: data/raw/{filename}")

    # Step 3 — agent ingests the markdown file
    run_ingest(md_filename)
