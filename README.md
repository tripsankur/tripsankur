<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
  <img src="assets/banner-light.svg" width="100%" alt="Ankur Tripathi: data and AI engineering lead in Sydney. Data platforms people can trust, and the AI tools and agents that run on them." />
</picture>

I'm a data & AI engineering lead in Sydney with 14 years across telecom and banking. By day I design and
run governed lakehouse platforms on Databricks. Outside work I build with Claude Code: agents, skills and
small pipelines that do real work and still let a person approve what ships.

### the one i'd start with

**[brain-os](https://github.com/tripsankur/brain-os)**: Claude Code forgets everything between sessions.
brain-os gives it a memory in a plain Markdown (Obsidian) vault: every session is journalled automatically,
`/brain end` curates status and decisions, and the next session starts with the context it needs.

```
/plugin marketplace add tripsankur/brain-os
/plugin install brain-os@brain-os
```

### the rest

- [**pipeline-factory**](https://github.com/tripsankur/pipeline-factory): a Databricks App that turns
  interface contracts into reviewed, reconciled ingestion pipelines. The LLM writes the specs, metadata
  drives behaviour, one static engine executes, and a person approves every gate.
- [**databricks-ingestion-framework**](https://github.com/tripsankur/databricks-ingestion-framework): the
  engine behind it. One versioned codebase, any number of sources, all per-source behaviour in metadata.
- [**claude-code-skills**](https://github.com/tripsankur/claude-code-skills): slash commands that research,
  draft, critique and format social content, with a critic agent that can send drafts back.
- [**insta-ai-carousels**](https://github.com/tripsankur/insta-ai-carousels): multi-page Instagram
  automation on the Anthropic SDK. Structured outputs, sourced facts, and a self-critique and fact-check
  loop every post must pass.
- [**clip-and-post**](https://github.com/tripsankur/clip-and-post): long video to short vertical clips,
  with Claude Haiku scoring the segments. Dry-run by default.
- [**ai-tutor-feed**](https://github.com/tripsankur/ai-tutor-feed): a Data & AI learning podcast and
  course site generated from written notes ([listen](https://tripsankur.github.io/ai-tutor-feed/)).

### the day job

Design and delivery lead for data engineering at Optus. I architected a retention and archival lakehouse on
Azure Databricks (540+ billion records), built self-service Databricks Apps with governance in Unity
Catalog, and wrote the standards 50+ builders use to ship their own apps. I talked about that at Databricks
Data + AI World Tour Sydney 2026.

### what i like

- building with Claude Code, and finding where agents help and where a human still has to decide
- data platforms that make data self-service without making it unsafe
- trading systems: market-structure indicators and backtests in TradingView, MT5 and Python
- teaching: conference talks, weekly LinkedIn posts, and the AI Tutor podcast

[LinkedIn](https://www.linkedin.com/in/tripathi-ankur)
