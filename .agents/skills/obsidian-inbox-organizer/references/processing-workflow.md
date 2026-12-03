# Batch organization and verification

## Establish a baseline

Snapshot the requested paths before processing and leave captures added during the run for the next pass. Record Git status when the vault is a checkout. For batch work or duplicate investigation, run the read-only [inventory script](../scripts/preflight_inventory.py) with Python 3 from the vault root.

```bash
python3 .agents/skills/obsidian-inbox-organizer/scripts/preflight_inventory.py . --pretty
```

If Python is unavailable, inventory the relevant paths and source URLs with available tools. The script lists candidates, including deliberate citations to the same URL. Compare stable post IDs and canonical URLs, then exact file hashes and meaning as needed. Use Obsidian CLI for links and properties when available. Otherwise, search the Markdown and inspect affected links before moving or renaming anything. Preserve the basename and skip moves with unresolved path-dependent links until those links can be handled safely.

## Read what matters and write once

Use the original page, publisher, maintainer, standard, or reliable saved excerpt. Check material attachments and preserve them. For video, use an attributable description or transcript and label what you could inspect. For a signed image URL, retain a material image locally when available and keep its source identity. Skip decorative previews and tracking assets. Mark a login, missing transcript, broken link, or unreadable image once beside the affected capture, and update that marker only when the evidence or next check changes.

Write the smallest result that serves later retrieval. Keep essential quotations and attribution. Exclude copied pages, comments, OCR dumps, and transient URLs from the canonical note unless they carry unique evidence. Retire absorbed captures after checking the destination. In routine organization, archive recoverable originals when the provenance or completeness of extraction calls for it. Remove fully absorbed text only within the authorized scope and after verifying its recoverability. Never delete attachments without explicit permission.

## Verify by scenario

- **Two shares of the same article:** Keep one canonical evidence unit and any unique context. A second pass should produce no new note, duplicate link, or date-only churn.
- **Social post plus inaccessible video:** Document what the saved excerpt supports and record the missing original or transcript. Keep the unresolved evidence.
- **A copied task prompt and related Knowledge:** Keep one copyable row for each distinct intent and link to the existing durable rules. Check that the pasted prompt makes sense in a fresh task.
- **A move or merge:** Confirm destination contents, link resolution, attachment references, and unique evidence. Check affected Base views when their inputs changed. Repeat the inventory after a substantial batch.

For skill changes, compare outputs on representative captures such as these. Check discovery descriptions, resource paths, and local-only data handling. Record which checks were exercised and any limits.

## References for maintaining the skill

- [OpenAI Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Anthropic Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Agent Skills specification](https://agentskills.io/specification)
- [Obsidian CLI](https://obsidian.md/help/cli)
