# Vault destinations and formats

Reuse the vault's established folders, language, and conventions. Use this map when the vault has no applicable convention.

| Folder | Holds |
| --- | --- |
| `00 Inbox` | Untreated captures and unresolved evidence |
| `10 Sources` | Traceable external evidence |
| `20 Knowledge` | Reusable understanding, criteria, or methods |
| `30 Projects` | Outcome-oriented work, courses, and reviews |
| `90 Archive` | Retired material retained for provenance or recovery |
| `99 System` | Local views, templates, and a task prompt library when requested |
| `Attachments` | Local evidence and media |

Use `type` (`source`, `knowledge`, `project`) and `status` (`inbox`, `active`, `reference`, `archived`) where the note and views need them. Keep `areas`, `topics`, and `entities` as YAML lists. Reuse existing values first. Use `work`, `learning`, and `life` for stable responsibility domains, topics for disciplines or technologies, and entities for named people, organizations, products, repositories, and works. Use a stable `source` URL and ISO dates for `captured` and `review_after` when known or useful. Keep current review dates for material decisions and unstable facts. A text `evidence_gap` can surface the exact missing image, section, transcript, or source in a Base. Clear it after resolution. Use the note body for attempts and next inputs.

## Sources

Preserve the origin, the claims that matter, and their limitations. Separate what the author said from independently checked facts, user context, and AI inference. A short social post can be one cited bullet inside a canonical note if its evidence and URL remain clear. Add wikilinks only for a specific supporting, conflicting, complementary, or practical relationship.

For software, tools, APIs, and repositories, verify the relevant capabilities in primary material. Explain inputs, outputs, permissions, maturity, and limitations that affect use. Where adoption is plausible, give a concrete case with required context, intended outcome, and a safe acceptance check. Label inferred applications. For security material, focus on defensive assessment, remediation, or evidence review within authorized scope. Document the scope and data boundary for any relevant example. Reading about a capability grants no authority to install, connect, submit data, scan, purchase, or deploy.

## Knowledge and prompts

Center a Knowledge note on a question, decision, or task the user will return to. Include evidence, boundary conditions, and a concrete application or verification method. Label AI synthesis and retain meaningful uncertainty. Merge updates into the existing note.

- **System Prompt:** Maintain one copy-ready section per Knowledge note that has durable decision rules. Include scope, reasoning, evidence standards, authorization boundaries, and the expected behavior on future requests. Use available context and ask for the minimum missing input. Keep the prompt self-contained within its intended use and update it with the note.
- **Task prompt library:** When requested, maintain one local Markdown table in the user's chosen location or `99 System`. Use the requested columns and language. Write the text to paste directly into a chat. Preserve intentional wording and keep recurring variants only when they serve different situations. Link to source notes or System Prompt sections outside the copyable cells. When adapting a claim such as a performance target, include the measurement and acceptance criteria. Search existing rows by intent before adding another.

## Projects and recurring reviews

Keep project notes tied to an outcome. Use one course hub and lesson notes under `30 Projects/Courses/` when the vault follows this layout. Put reviews in `30 Projects/Work Reviews/<year>/` and maintain one annual overview. Distinguish reported outcomes, plans, source advice, and AI proposals. Ground recommended MVPs and acceptance criteria in the repeated work evidence. Use [technology-radar.md](technology-radar.md) for current technology research.
