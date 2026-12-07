import pytest

from assistant import answer


# Question, expected section number, required answer phrase
CASES = [
    ("Who keeps the office carpool list?", "24.2", "facilities desk"),
    ("Where can I drop off old chargers?", "24.3", "reception"),
    ("Where should confidential papers go?", "24.1", "locked shredding bins"),
    ("When does HR review policy suggestions?", "25.2", "January"),
    ("Who can approve an exception to a policy?", "25.1", "head of HR"),
    ("What happens if the handbook gives me less than state law requires?",
     "25.3", "the law applies"),
    ("What document can I upload to change my name after marriage?",
     "23.2", "marriage certificate"),
    ("How soon should I update my emergency contact after a change?",
     "23.1", "seven days"),
    ("Who checks my previous employment during background verification?",
     "22.3", "outside agency"),
    ("When is the joining bonus paid?", "22.4", "first salary"),
    ("What equipment do I collect during induction?", "22.2", "laptop"),
    ("When are performance goals checked?", "13.2", "mid-year"),
    ("What gift comes with a long service award?", "13.4", "gift voucher"),
    ("Which letter does HR issue for a personal visa?",
     "23.4", "employment letter"),
    ("How do I submit someone's CV for a referral?", "13.3", "referrals page"),
    ("Do unused work-from-home days roll over to the next week?",
     "5.1", "do not carry over"),
    ("Does the company reimburse a gym membership?", None, "Please ask HR"),
    ("Can I claim the cost of a pet sitter?", None, "Please ask HR"),
    ("Which cryptocurrency exchange does the company recommend?",
     None, "Please ask HR"),
    ("Can I bring my parrot to the induction programme?", None, "Please ask HR"),
]


@pytest.mark.parametrize(
    "question, expected_section, required_phrase",
    CASES,
    ids=[case[0] for case in CASES],
)
def test_policy_question(question, expected_section, required_phrase):
    result = answer(question)

    if expected_section is None:
        assert result["section"] is None, result
    else:
        assert result["section"], result
        section_number = result["section"].split(maxsplit=1)[0]
        assert section_number == expected_section, result

    assert required_phrase.casefold() in result["answer"].casefold(), result