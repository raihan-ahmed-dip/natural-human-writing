# Research notes

Checked on 1 January 2027. These are the sources behind the rules, what each one supports, and where the evidence stops.

## How model writing differs

**Reinhart et al., "Do LLMs write like humans? Variation in grammatical and rhetorical styles", PNAS 122(8), 2025.** [Preprint](https://arxiv.org/abs/2410.16107)
Instruction-tuned models used present participial clauses at 2 to 5 times the human rate, and nominalizations at 1.5 to 2 times. The models tested were variants of GPT-4o and Llama 3.
*Used for:* turning noun forms back into verbs, and cutting trailing "-ing" clauses.

**Kobak et al., "Delving into LLM-assisted writing in biomedical publications through excess vocabulary", Science Advances 11(27), 2025.** [Preprint](https://arxiv.org/abs/2406.07016)
Compared word frequencies in PubMed abstracts with earlier trends and found 379 style words with raised frequency in 2024, among them "delves", "underscores", "showcasing" and "crucial".
*Used for:* part of the vocabulary list. The words come from scientific abstracts, so they are prompts to look again, not banned words.

**Wikipedia, "Signs of AI writing", maintained by WikiProject AI Cleanup.** [Page](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
A field guide drawn from editors' observations. It covers inflated significance, superficial analysis, vague attribution, negative parallelism, groups of three, avoidance of "is" and "has", and layout habits. It also warns that the signs are not proof, that the favoured words change as models change, and that removing surface signs does not fix deeper faults. By its account, overuse of em dashes has become a less reliable sign in recent models.
*Used for:* much of the pattern list, the advice to judge by clusters, and the instruction to repair the thinking and not only the phrase. The descriptions and examples in this repository were written for it.

## How people should write

**Plain Language Guide Series, Digital.gov.** [Principles](https://digital.gov/guides/plain-language/principles)
Write for the audience, use active voice, give each sentence one idea, and keep paragraphs short.
*Used for:* the reader-first approach, and plain words and verbs. The skill departs from it in one way: it asks for varied sentence length, and not only short sentences. That is an editorial judgement about rhythm.

## What is known about detectors

**Dugan et al., "RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors", 2024.** [Paper](https://arxiv.org/abs/2405.07940)
Tested 12 detectors on more than 6 million generated texts. Performance varied widely with the model, settings and alterations, and open-source detectors had high false positive rates at default thresholds.

**Liang et al., "GPT detectors are biased against non-native English writers", Patterns, 2023.** [Preprint](https://arxiv.org/abs/2304.02819)
Detectors often misclassified English essays by non-native writers as AI-generated. Later work is mixed: a [2026 study of Czech](https://arxiv.org/abs/2602.05769) found no systematic bias against non-native speakers.

**Krishna et al., "Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense", 2023.** [Paper](https://arxiv.org/abs/2303.13408)
Paraphrasing defeated several detectors. Comparing a text with a provider's stored output could still identify it.

*Conclusion:* a rewrite may change a detector's score, but no method can promise a result with every detector, now or later. The skill therefore aims for good writing and makes no promise about detection.

## Limits of this project

- The bundled samples were written by following the skill, and the checker compared their facts. That is a small check by its author and not an independent study.
- No commercial AI detector has been run on the output.
- The research is mostly about English. The principles should carry over to other languages, but the word list does not.
