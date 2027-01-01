# Specialized text

Default: leave it alone. Precision and convention matter more than natural flow here, and readers expect the standard form.

| Field | Keep exactly |
|---|---|
| **Legal** | Clauses, defined terms and their capitals, "shall", "must" and "may", numbering, cross-references, citations, party names, dates |
| **Medical** | Drug names, doses, units, routes, frequencies, diagnoses, codes, warnings, contraindications, stated uncertainty |
| **Engineering** | Specifications, tolerances, units, standards (ISO, IEC, ASTM), part numbers, equations, "shall" and "should" requirements, procedure order |
| **Code** | Source, commands, configuration, file paths, identifiers, error messages, logs, API names, indentation |
| **Scientific** | Methods, statistics, symbols, species names, variables, citations, hedging |
| **Financial and tax** | Figures, currency, account terms, required disclosures, rates and periods |
| **Regulatory and safety** | Mandated wording, signal words (DANGER, WARNING, CAUTION), labels, form fields |
| **Quotations** | Every word inside the quotation marks, including mistakes |

## Which case is it?

1. **All specialized.** Return the text unchanged. Report suspected errors separately, for example: "Clause 4.2 refers to clause 9, but the document ends at clause 8."
2. **Mixed.** Mark the specialized spans, copy them exactly, and rewrite the prose around them.
   A request to "humanize" a patient message, lease email or safety notice belongs here. The instructions stay word for word while the opening and closing become warmer. Tell the user the middle was left alone, and offer a plain-language version for a qualified person to approve.
3. **The user explicitly asks to simplify specialized text**, such as a patient leaflet or a contract summary. Write it as a separate plain-language version, keep every figure, condition and warning, and say that the original remains the authority.
4. **New specialized text.** Use the field's normal format. Do not invent statutes, cases, doses, standards, test results or references. Mark what a qualified person must confirm.

If you are unsure whether a sentence is specialized, treat it as specialized.

## Code

Do not change code to alter its style. Comments, commit messages, README prose and documentation around the code are ordinary prose and can be rewritten, provided the technical claims stay accurate. Leave licence headers, docstring formats read by tools, and comments that act as directives (`# noqa`, `// eslint-disable`) alone.

## Example of mixed text

Source: "I hope this finds you well! Kindly note the crucial provision below. 'The Tenant shall give no less than sixty (60) days' written notice.' Please leverage this information accordingly."

Result: "Please note this clause: 'The Tenant shall give no less than sixty (60) days' written notice.'"

The clause is identical, and "no less than" has not become "about" or "two months".
