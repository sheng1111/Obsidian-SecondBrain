# Batch verification and migration

Take a snapshot of the requested files. For media-heavy batches, run `python3 scripts/capture_manifest.py <scope>` from the skill directory, or pass the full script path from the vault root. Use [preflight_inventory.py](../scripts/preflight_inventory.py) for duplicate candidates across the vault. Inventory output is private. Treat matches as candidates and decide equivalence from stable IDs, canonical URLs, hashes, and meaning.

An organization run succeeds when every in-scope capture has an outcome: integrated, waiting on a material gap, or retained for reference. Confirm the user can find the resulting answer or task through a link, search, or a Base view. Keep the source identity and unique evidence reachable. Verify the result before moving a capture.

- Prefer the Obsidian CLI for moves and renames. If unavailable, check path-dependent links and relative embeds before a same-name move. Update related links and spot-check backlinks.
- Move fully integrated originals to the archive if retained. Keep captures with a material unresolved gap in a dedicated queue. Only remove absorbed text within the authorized scope and after verifying recoverability. Preserve attachments unless deletion is explicitly authorized.
- For a redesign, use representative captures and retrieval questions as acceptance tests. Show how a note is found, updated, and reused. Use a Markdown home note for task-oriented links and a Base for operational queues when these improve navigation.
- Verify duplicate-free updates on unchanged input. An inventory rerun tests deterministic bookkeeping. Revisit a real capture to verify whether the workflow improves evidence recovery.

## Worked examples

- A share contains a subtitle video behind a failed page. Resolve the post, find the public embed or publisher's original, and inspect relevant timestamps. Label an unobserved speech claim separately from visible slides.
- An expired remote carousel includes a method absent from the caption. Check the post for fresh image links or a matching local copy. If unavailable, leave the specific slides open in the queue while integrating verified caption text.
- A known engineering method appears in two sources. Update the canonical decision note and link each source only for the claim it supports. Add a reusable task prompt if requested.

[Obsidian CLI](https://obsidian.md/help/cli) · [Obsidian Bases](https://obsidian.md/help/bases) · [Andy Matuschak on concept-oriented notes](https://notes.andymatuschak.org/z5E5QawiXCMbtNtupvxeoEX)
