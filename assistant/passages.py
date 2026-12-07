from dataclasses import dataclass

from .handbook import Section


@dataclass(frozen=True)
class Passage:
    citation: str
    text: str


def _table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def build_passages(sections: list[Section]) -> list[Passage]:
    passages = []

    for section in sections:
        paragraph = []
        headers = []

        # The final blank line flushes the last paragraph.
        for line in [*section.text.splitlines(), ""]:
            line = line.strip()

            if line and not line.startswith("|"):
                headers = []
                paragraph.append(line)
                continue

            if paragraph:
                passages.append(Passage(section.citation, " ".join(paragraph)))
                paragraph.clear()

            if not line:
                headers = []
                continue

            cells = _table_cells(line)
            if not headers:
                headers = cells
                continue

            if all(cell.strip("-: ") == "" for cell in cells):
                continue  # Markdown table separator

            if len(cells) == len(headers):
                text = "; ".join(
                    f"{header}: {value}" for header, value in zip(headers, cells)
                )
                passages.append(Passage(section.citation, text))

    return passages