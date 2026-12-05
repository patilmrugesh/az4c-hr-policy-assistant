from assistant.handbook import parse_sections

def test_travel_section_keeps_its_citation_and_table():
    table = (
        "| Grade | Hotel limit per night |\n"
        "|---|---|\n"
        "| G2 | ₹3,500 |"
    )
    markdown = (
        "## 6. Travel\n\n"
        "### 6.2 Domestic travel allowances\n\n"
        f"{table}\n\n"
        "## 7. Expenses\n\n"
        "This chapter explains how to claim expenses.\n"
    )

    sections = parse_sections(markdown)

    assert len(sections) == 1
    assert sections[0].citation == "6.2 Domestic travel allowances"
    assert sections[0].text == table


def test_superseded_policy_is_skipped_but_abbreviations_are_kept():
    markdown = (
        "### 5.1 Hybrid work policy\n\n"
        "Employees work from home two days a week.\n\n"
        "### A.1 Work from home policy 2023\n\n"
        "Employees could work from home four days a week.\n\n"
        "### B.1 Abbreviations\n\n"
        "WFH means work from home.\n"
    )

    sections = parse_sections(markdown)

    assert [section.number for section in sections] == ["5.1", "B.1"]
    assert sections[0].text == "Employees work from home two days a week."