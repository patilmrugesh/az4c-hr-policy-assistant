# How the HR assistant finds an answer

## Splitting the handbook

I split the handbook by numbered section so every answer has a citation. Within each section, I use one paragraph or one table row as a searchable passage. Each table row keeps its column labels. For example, a travel row can contain both a daily allowance and a hotel limit. Keeping those labels tells the reader which amount applies.

Fixed-size chunks would be simpler, but a chunk boundary could separate a row from its headers. Overlapping chunks could recover some context at the cost of indexing the same text twice. The handbook already has consistent headings and tables, so I used that structure. The parser skips Appendix A because it contains superseded policies.

## Choosing a search method

I used weighted keyword search. A term that appears in few passages, such as a grade code, gets more weight than a common word like “employee.” A match in the section heading also gets a small bonus. This approach runs locally and makes it straightforward to inspect why a passage ranked first.

I also considered vector search for paraphrases and hybrid search for combining semantic matches with exact terms. I did not benchmark either approach. My measured comparison was between two versions of the keyword search.

## Deciding when to refer someone to HR

The assistant checks how much of the question’s weighted vocabulary appears in the best passage. If coverage is below 65%, it returns “Please ask HR” with no citation. Otherwise, it returns the handbook passage and its section, provided the passage fits the answer length limit.

The 65% cutoff is a heuristic. A question can mention a real policy and still ask something the policy does not cover. One test asks whether an employee can bring a parrot to induction. The handbook describes induction, but gives no answer about pets.

## Evaluation

The 20 cases in `tests/test_policy_questions.py` include 16 questions with handbook answers and four that should go to HR. For a supported question, the test checks the section number and a required phrase. For an unsupported question, it checks the referral and empty citation.

| Version | Supported questions | Correct HR referrals | Total |
| --- | ---: | ---: | ---: |
| Before the vocabulary changes | 14/16 | 4/4 | 18/20 |
| After the vocabulary changes | 16/16 | 4/4 | 20/20 |

Both initial misses were unnecessary referrals. One employee asked where to “drop off” old chargers, while the handbook said the chargers could be “dropped” at reception. Another asked what “equipment” they would collect during induction, while the handbook named the laptop. Normalizing those terms recovered both answers.

These are development-set results. I used the two failures to improve retrieval, so 20/20 measures performance on these known questions. A useful next evaluation would use independently written questions about policy exceptions and questions with two parts.