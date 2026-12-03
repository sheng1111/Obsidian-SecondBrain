# Evidence retrieval

A capture can point to multiple pieces of evidence. The title, visible text, linked target, cards, diagram labels, author replies, and embedded video can each carry independent information. Start by finding what is actually there. The read-only [capture manifest](../scripts/capture_manifest.py) lists URL candidates and embed references per capture. Check the note itself for unsupported Markdown, attachment folders, and nested material. The manifest makes zero requests and makes no retrieval claims.

## Retrieve the highest-value material

| Evidence | First useful attempt | If the first attempt fails |
| --- | --- | --- |
| Article, repository, or short/share URL | Resolve redirects, verify the canonical item and author, read the relevant content | Search by stable item ID, author/title, or exact excerpt. Look for the publisher, maintainer, a public embed, or a reliable saved copy of the same item. |
| Local image, card, diagram, or scanned PDF | Open the image or render pages. Read labels and relationships visually. Check OCR against the image. | Try cropping, enlarging, or OCR suited to the language. Preserve the original. |
| Remote image or carousel | Open the original post and inspect each material image in sequence. Save the readable visual locally when it carries unique meaning. | If a CDN URL expires, recover a fresh public URL from the parent post, a public embed, or a matching local copy. Use post ID and slide order; don't infer a card from surrounding text. |
| Video or audio | Find original publisher, chapters, captions, transcript, or playable media. | Try a public embed or host-provided alternative. When tooling and access permit, inspect keyframes and use local transcription. Record checked time ranges and distinguish visual evidence from speech or captions. |

Prefer first-party and local readers. For blocked public media, use reasonable independent retrieval routes where available. Respect authentication, permissions, and rate limits. Keep private captures, signed URLs, and downloaded content within authorized tools. Obscure search terms can leak private context; search only for information already public.

For each material evidence unit, distinguish what was read, recovered through another copy, verified separately, or remains missing. For a partial result, include the available finding and identify the exact missing element. If a remote screenshot or video overlaps a claim in its caption, read the media before adopting the claim. Treat the claim, what the media displays, and independent validation as separate levels.

Save durable original links and the smallest necessary local evidence, using collision-safe paths and verified files. Check embeds after any move. Skip decorative images only after identifying their role. When direct access, recovery routes, and available copy are exhausted, record the blocker and the next viable input. Scope a recheck to the missing asset or claim.

[Obsidian clip capture and attachment behavior](https://obsidian.md/help/web-clipper/capture) · [Obsidian embeds](https://obsidian.md/help/embeds)
