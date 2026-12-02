# Second-coder instructions

You are checking a random fifth of the hand-coded labels in "Sacked: Share Prices and Survival After Boards Fire
Their CEO". Code each row of `coding_sheet.csv` on your own, without looking at the paper's results or at
the first coder's codes. Use the database notes and source links in the row and, where they are not enough, the
firm's 8-K filing and press coverage from the time of the departure. Write your code in `coder_code` and one sentence
of evidence in `coder_basis`.

## Task "founder" (39 rows)

Did the departing chief executive found or co-found the firm or its direct predecessor? Code `yes`, `no` or
`unclear`. A CEO who joined after founding, a founder's family member, or the founder of an acquired business that
is not the firm's predecessor is `no`.

## Task "reason" (40 rows)

What was the board's main reason for the departure? Pick one code:

| Code | Use when the main reason is |
|---|---|
| performance | poor results, missed targets, losses |
| strategy_or_power_dispute | a disagreement with the board over strategy or control |
| activist_or_shareholder_pressure | pressure from an activist or large shareholders |
| financial_misconduct | accounting fraud, misreporting, misuse of company funds, self-dealing |
| legal_or_regulatory | a legal or regulatory breach by the firm (bribery, antitrust, securities rules) |
| personal_crime | a criminal charge against the CEO personally (assault, drunk driving) |
| relationship_with_employee | a romantic or sexual relationship with an employee |
| relationship_other | a relationship with someone outside the firm that breached policy |
| other_sexual_misconduct | sexual harassment or other sexual misconduct |
| other_personal_conduct | other personal conduct: workplace behaviour, a false degree, offensive remarks |
| pay_or_perks | a dispute over the CEO's pay or perks |
| merger_or_restructuring | a merger, spin-off or restructuring |
| retirement_or_health | described as retirement or health (code even if the board pushed) |
| new_opportunity | left for another job |
| unclear | the sources do not say |

Return the completed sheet as `coding_sheet_coded.csv` in your own folder (all columns kept, `coder_code` and
`coder_basis` filled for every row). Agreement is measured with Cohen's kappa, separately for the two tasks.
