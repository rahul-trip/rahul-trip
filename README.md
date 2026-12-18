<!-- The phone rules leave out the space in "scheme:dark" on purpose: GitHub's theme script rewrites the spaced form and would show the phone picture on desktops. -->
<p><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="assets/header-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/header-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-wide-dark.svg">
  <img src="assets/header-wide-light.svg" width="100%" alt="Rahul Tripathi, Generative AI Architect. I design LLM platforms and agent systems, and take them to production. Contributor to LangChain and Pebblo, past maintainer of Seagate cortx-utils, maker of Outbound. Drawn as an agent run with five steps: experience, 10+ years in software and data; merged upstream, LangChain 14, Pebblo 16, CORTX 85; shipped systems, agents, RAG, NL-to-SQL and self-hosted LLMs; Outbound, my product, in invite-only alpha; contact, open to remote architect roles and advisory.">
</picture></p>

**[thehumanfriend.com](https://thehumanfriend.com/)** &nbsp;·&nbsp; [Blog](https://thehumanfriend.com/blog/) &nbsp;·&nbsp; [Resume](https://thehumanfriend.com/Rahul-Tripathi-Resume.pdf) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/rahult18/) &nbsp;·&nbsp; [hello@thehumanfriend.com](mailto:hello@thehumanfriend.com) &nbsp;·&nbsp; [Book a call](https://calendly.com/rahul-psit-ec/new-meeting)

I started with telecom data pipelines in 2015 and have worked on generative AI for the last 3.5+ years. Most of that work sits around the model: who may read which document, what a call costs, and what an agent is not allowed to do.

## What I'm building currently: Outbound

[Outbound](https://thehumanfriend.com/outbound/) finds companies that fit your brief, researches each one and writes a short first note. It works for people looking for customers and for people looking for a job. It never sends anything: you approve a note, and it appears as a draft in your own mailbox.

<p><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="assets/outbound-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/outbound-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/outbound-wide-dark.svg">
  <img src="assets/outbound-wide-light.svg" width="100%" alt="Outbound's eight stages in order: intake, research, qualify, people, email, copy, review, draft. Research and copy run on LangGraph. In review, a person approves. Every paid call goes through a cache, a budget check, the call and a ledger row. Every tenant is isolated with Postgres row-level security.">
</picture></p>

Three decisions that shaped it:

- **LangGraph runs two stages of the eight.** The rest is a plain state machine, because that is easier to debug. [Why](https://thehumanfriend.com/blog/langgraph-or-state-machine/)
- **The model judges, code keeps the score.** Each criterion gets a verdict with evidence, and fixed weights do the arithmetic. [Why](https://thehumanfriend.com/blog/model-judges-code-scores/)
- **The leads table is the queue.** No Celery, no Redis. [Why](https://thehumanfriend.com/blog/table-as-the-queue/)

<details>
<summary>See the approval screen (demo data)</summary>
<br>
<a href="https://thehumanfriend.com/outbound/"><img src="assets/outbound-review.png" alt="Outbound's approval screen: a short draft, its checks for a verified email, suppression and an opt-out line, and a button that saves it as a draft in the mailbox."></a>
</details>

## Merged upstream

A RAG app copies documents into a vector store and forgets who was allowed to read them. With Daxa, I worked on fixing that inside LangChain, so retrieval can respect each reader's permissions.

| Project | Merged PRs | What went in |
|:--|--:|:--|
| [LangChain](https://github.com/langchain-ai/langchain/pulls?q=is%3Apr+author%3Arahul-trip+is%3Amerged) | 14 | Authorized identities in `PebbloSafeLoader` ([#20055](https://github.com/langchain-ai/langchain/pull/20055)), retrieval API calls in `PebbloRetrievalQA` ([#21958](https://github.com/langchain-ai/langchain/pull/21958)), richer SharePoint metadata ([#22248](https://github.com/langchain-ai/langchain/pull/22248)) |
| [Pebblo](https://github.com/daxa-ai/pebblo/pulls?q=is%3Apr+author%3Arahul-trip+is%3Amerged) | 16 | Sample apps, server logging, linting and docs for Daxa's data governance layer |
| [langchain-google](https://github.com/langchain-ai/langchain-google/pulls?q=is%3Apr+author%3Arahul-trip+is%3Amerged) | 2 | Authorized identities ([#110](https://github.com/langchain-ai/langchain-google/pull/110)) and owner, source and size metadata ([#179](https://github.com/langchain-ai/langchain-google/pull/179)) in `GoogleDriveLoader` |
| [LangChain docs](https://github.com/langchain-ai/docs/pulls?q=is%3Apr+author%3Arahul-trip+is%3Amerged) | 2 | The right default file types and the Google Sheets API prerequisite for `GoogleDriveLoader` ([#8876](https://github.com/langchain-ai/docs/pull/8876), [#8891](https://github.com/langchain-ai/docs/pull/8891)) |
| [Haystack](https://github.com/deepset-ai/haystack-core-integrations/pulls?q=is%3Apr+author%3Arahul-trip+is%3Amerged) | 1 | Whisper stores audio file paths as strings in document metadata ([#4479](https://github.com/deepset-ai/haystack-core-integrations/pull/4479)) |
| [Redis Vector Library](https://github.com/redis/redis-vl-python/pulls?q=is%3Apr+author%3Arahul-trip+is%3Amerged) | 3 | JSON loading keeps the whole document ([#933](https://github.com/redis/redis-vl-python/pull/933)); the semantic router saves its vectorizer's data type ([#936](https://github.com/redis/redis-vl-python/pull/936)) and checks a route exists before adding references ([#938](https://github.com/redis/redis-vl-python/pull/938)) |
| [Google Stitch skills](https://github.com/google-labs-code/stitch-skills/pulls?q=is%3Apr+author%3Arahul-trip+is%3Amerged) | 1 | How to recover Stitch screens after a request times out ([#155](https://github.com/google-labs-code/stitch-skills/pull/155)) |
| [Seagate CORTX](https://github.com/Seagate/cortx-utils/pulls?q=is%3Apr+author%3Arahul-tripathi-git+is%3Amerged) | 85 | MessageBus, ConfStore and core utilities across five repositories (77 PRs are in `cortx-utils`), from my [earlier account](https://github.com/rahul-tripathi-git) |

**I was also a maintainer of [Seagate/cortx-utils](https://github.com/Seagate/cortx-utils)**, the shared library behind Seagate's open-source CORTX object storage. Besides my own 77 PRs there, I [reviewed 186 from other people](https://github.com/Seagate/cortx-utils/pulls?q=is%3Apr+reviewed-by%3Arahul-tripathi-git+-author%3Arahul-tripathi-git) and merged 26 of theirs. The repository is now archived.

My own small library is [llmkit](https://github.com/rahul-trip/llmkit): LangChain helpers that make switching models a config change, with optional Phoenix tracing.

For fun, I built [Bangalore Rush](https://www.roblox.com/games/77400864819073/), a Roblox street racer set in a future Bengaluru, in a few days with AI agents doing the hands-on work: Claude Code, plus the Roblox Studio, Blender and Stitch MCP servers. [Code](https://github.com/rahul-trip/Roblox-Bengalore-Rush-).

## Built at work

That code is private, so here is the short version. The [case studies](https://thehumanfriend.com/#systems) have the architecture and trade-offs.

- **No-code agent platform, Cisco.** Teams build agents over their own knowledge, JIRA and CDETS. Around 200 to 300 teams used it in its first hackathon.
- **Smart Reporting and DocBot, Duke Energy.** Plain-language questions over a database, with SQL-injection defences, and document RAG with access control per document. Both went from proof of concept to MVP.
- **Service assistant, Thermo Fisher Scientific.** Answers technicians from product documentation and service tickets. It made resolutions 65% more efficient.
- **Self-hosted inference.** vLLM and Text Embeddings Inference behind LiteLLM and Nginx. The trial held 22 concurrent users on one 20 GB GPU.

**I work with** Python, LangGraph, LangChain, LlamaIndex, MCP, FastAPI, PostgreSQL, pgvector, Qdrant, Milvus, vLLM, LiteLLM, Docker, Kubernetes, Terraform and GCP.

## From the blog

- [Guardrails in code, not only in the prompt](https://thehumanfriend.com/blog/guardrails-in-code/)
- [Stopping an agent from inventing facts about a person](https://thehumanfriend.com/blog/grounding-claims-about-a-person/)
- [Designing an MCP server for a multi-tenant product](https://thehumanfriend.com/blog/designing-an-mcp-server/)
- [When a rules engine beats an LLM](https://thehumanfriend.com/blog/when-not-to-use-an-llm/)

[All 15 posts](https://thehumanfriend.com/blog/)

---

Building something like this, or want a second pair of eyes on the architecture? [Write to me](mailto:hello@thehumanfriend.com).
