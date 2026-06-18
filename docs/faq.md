# FAQ

## Is Agentic Learning a memory system?

No. Agentic Learning is a research-to-learning workflow scaffold. It can sync to
`agent-wiki`, but the core pipeline works without any wiki backend.

## Why are studies ignored by default?

Studies often contain unpublished research ideas, converted sources, PDFs,
lecture drafts, or personal learning notes. The scaffold is public; studies are
private unless explicitly published.

## Does the CLI download papers automatically?

The v0 CLI extracts references, writes manual checklists, and converts local
documents with MarkItDown. Agents or users still decide where to obtain papers
and whether each copy is appropriate to use.

## Why MarkItDown?

MarkItDown gives a consistent Markdown conversion path for PDFs and common
document formats. Agentic Learning wraps it with study-specific output paths and
manifest registration.

## Can I use the framework without OpenCode?

Yes. The deterministic CLI works from a shell. OpenCode adds role-specific agents
and `/al-*` commands.

## Can I publish a study?

Yes, but you must intentionally unignore or move that study into a public repo
and audit all source rights and private terms first.
