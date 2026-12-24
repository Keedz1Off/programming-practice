# Programming Practice

**A notes assistant for hands-on AppSec and AI agent security practice.**

I'm building a small Python app that lets a signed-in user ask for their notes. The security rule is simple. Each user can read only the notes they own.

## Planned design

```mermaid
flowchart LR
    User["User asks for their notes"] --> Agent["AI notes assistant"]
    Agent -->|"list_my_notes()"| Tool["Python tool"]
    Session["Server session"] -->|"Authenticated user ID"| Tool
    Tool -->|"Filter by owner_id"| DB[("SQLite notes")]
    CI["GitHub Actions"] --> Tests["Authorization tests"]
    Tests -.-> Tool
```

The server session supplies the user ID. The tool uses it to select that user's notes from SQLite. The tests will check the exact note IDs returned for each test account.

## Current progress

[agent.py](agent.py) contains an in-memory note reader and a draft ownership check. A local SQLite practice database is ready for the SQL exercises. The next step is to connect the reader to SQLite and write the authorization tests.

## How I work

I define the expected behavior, write the code myself and check normal and negative cases. AI helps me understand the code and review my attempts. I record my progress in the [journal](JOURNAL.md).

[Continue the lesson (Russian)](NEXT_LESSON.md) · [Current state](CURRENT_STATE.json) · [AI context](AI_CONTEXT.md) · [MatrixBound demo](https://github.com/Keedz1Off/MatrixBound-demo#workflow) · [Portfolio](https://github.com/Keedz1Off/AboutMe)
