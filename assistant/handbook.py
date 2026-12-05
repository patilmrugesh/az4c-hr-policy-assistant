"""Read current policy sections from the Markdown handbook."""

import re
from dataclasses import dataclass


SECTION_HEADING = re.compile(r"^### (\d+\.\d+|[A-Z]\.\d+)\s+(.+)$")


@dataclass(frozen=True)
class Section:
    number: str
    title: str
    text: str

    @property
    def citation(self) -> str:
        return f"{self.number} {self.title}"


def parse_sections(markdown: str) -> list[Section]:
    sections: list[Section] = []

    for block in re.split(r"(?m)(?=^#{1,3} )", markdown):
        heading, _, body = block.partition("\n")
        match = SECTION_HEADING.fullmatch(heading.strip())
        if match is None:
            continue

        number, title = match.groups()
        if number.startswith("A."):
            continue

        text = body.strip()
        if text:
            sections.append(Section(number, title, text))

    return sections