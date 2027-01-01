# Test results

Run on 1 January 2027. These are small checks by the project itself, not an independent study.

## Installing

Tested with Claude Code 2.1.358 on macOS, in a clean configuration folder:

| Route | Result |
|---|---|
| `/plugin` commands (run as `claude plugin marketplace add` and `install`) | Installed and enabled |
| `npx skills add` (version 1.13.0) | Installed |
| Copying the folder by hand | Files land in the right place |
| ZIP for the Claude app | The ZIP has the structure Anthropic asks for. The upload itself has not been tested. |

`claude plugin validate` passes.

## Writing

Separate Claude agents were given version 1.0.0 and six requests: a bakery's closing notice, a blog paragraph, a patient message, a post in the user's style, a contract clause and a cover letter. Another agent did the same six without the skill. After the fixes in version 1.1.0, three were repeated and a school trip message was added.

- In the rewrites, every number and link survived, with and without the skill.
- The contract clause and the medical instructions came back word for word, with and without the skill.
- Without the skill, some replies added details the user never gave, such as "so the team can have a proper rest" and "the piece of work I'm proudest of". With it, no comparable detail was found, though one cover letter offered to show the tracker, and the reply told the user so.
- Claude already writes fairly naturally when asked to. On these requests, the clearest gain from the skill was fewer invented details.

## AI detectors

Share of the text each site reported as AI-generated, one run each:

| Text | ZeroGPT | QuillBot |
|---|---|---|
| Blog paragraph before rewriting | 100% | 100% |
| Blog paragraph after rewriting | 100% | 19% |
| Cover letter written with the skill | 100% | 38% |
| Opening of the Gettysburg Address (1863) | 0% | not run |

The two sites disagree about the same words. Results on other texts, sites and dates will differ, and this is why the project makes no promise about detectors. The tests used version 1.0.0 output.
