from pathlib import Path
from ripgrepy import Ripgrepy
from agno.tools.file import FileTools

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
WIKI_PAGES_DIR = DATA_DIR / "wiki" / "pages"


def append_file(file_name: str, content: str) -> str:
    """Append content to the end of a file. Creates the file if it does not exist.
    Use this to add new entries to wiki/log.md without losing old entries.

    :param file_name: Path relative to data/ root, e.g. wiki/log.md
    :param content: Text to add at the end of the file.
    :return: Success message or error.
    """
    try:
        target = (DATA_DIR / file_name).resolve()
        if not target.parent.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("a", encoding="utf-8") as f:
            f.write(content)
        return f"Done: appended to {file_name}"
    except Exception as e:
        return f"Error appending to file: {e}"


def grep_wiki(keyword: str) -> str:
    """Search all wiki pages for a keyword and return matching lines with surrounding context.
    Use this to find which pages mention a specific term, name, or concept.

    :param keyword: The word or phrase to search for (case-insensitive).
    :return: Matches grouped by file with line numbers and 2 lines of context.
    """
    try:
        if not WIKI_PAGES_DIR.exists():
            return "No wiki pages found."

        result = (
            Ripgrepy(keyword, str(WIKI_PAGES_DIR))
            .with_filename()
            .line_number()
            .context(2)
            .ignore_case()
            .glob("*.md")
            .run()
            .as_string
        )

        if not result:
            return f"No matches found for '{keyword}' in wiki pages."

        return f"Search results for '{keyword}':\n\n{result}"
    except Exception as e:
        return f"Error searching wiki: {e}"


def get_tools():
    return [
        FileTools(
            base_dir=DATA_DIR,
            enable_save_file=True,
            enable_delete_file=False,
            enable_read_file=True,
            enable_read_file_chunk=True,
            enable_replace_file_chunk=True,
            enable_list_files=True,
            enable_search_files=False,
            enable_search_content=False,
            max_file_length=100000,  # ~25k tokens; agent must use read_file_chunk beyond this
        ),
        append_file,
    ]


def get_query_tools():
    """Read-only tools for the query agent."""
    return [
        FileTools(
            base_dir=DATA_DIR,
            enable_save_file=False,
            enable_delete_file=False,
            enable_read_file=True,
            enable_read_file_chunk=True,
            enable_replace_file_chunk=False,
            enable_list_files=True,
            enable_search_files=False,
            enable_search_content=False,
            max_file_length=100000,
        ),
        grep_wiki,
    ]
