# Connect Ayda to Claude

[Ayda](https://aydahq.com) is company memory that your company owns and runs.
It reads the sources your company connects, such as Slack, Google Drive, Gmail
and GitHub, and answers with a citation for every statement. The Ayda
connector lets Claude ask your company's Ayda, signed in as you, so Claude
sees only what you may see.

## Before you start

- Your company runs an Ayda installation, and an admin has switched on
  **Agent access** under **Settings**.
- You know your Ayda address. It is shown on Ayda's **Connect your agent**
  page, for example `https://acme.aydahq.com`.

## Add Ayda in Claude

This works in Claude on the web, Claude Desktop and Cowork.

1. In Claude, open **Customize** → **Connectors** and find **Ayda** in the
   directory.
2. Choose **Connect** and enter your Ayda address with `/mcp` at the end, for
   example `https://acme.aydahq.com/mcp`.
3. Sign in with your company account and allow access.

On a Team or Enterprise plan, an Owner can add Ayda once for the whole
organisation. Each member then chooses **Connect** next to Ayda and signs in.

If your Ayda address does not end in `aydahq.com`, add Ayda as a custom
connector instead: **Customize** → **Connectors** → **Add** → **Add custom
connector**, name it `Ayda`, paste your address with `/mcp` at the end, then
choose **Continue**, **Add** and **Connect**.

In Claude Code, run:

```bash
claude mcp add --transport http --scope user ayda https://<your-ayda-host>/mcp
```

Then run `/mcp`, choose `ayda` and sign in.

## What Claude can do with Ayda

Most tools only read. Each answer comes from records your account can see.

| Tool | What it does |
| --- | --- |
| Ask Ayda (`ask`) | Answers a question with citations |
| Search evidence (`search`) | Finds the passages that match a phrase |
| Get record (`get_record`) | Reads one thread, meeting or document in full |
| Find records about a subject (`find_records`), List records (`list_records`) | Find or list the records on a subject |
| Find person (`find_person`) | Finds a colleague and what they work on |
| Timeline (`timeline`) | Shows what happened over a period |
| Explore graph (`explore_graph`) | Follows links between people, projects and records |
| Open loops (`open_loops`), Today's rundown (`today`) | Show what you owe, what others owe you and what changed |
| List sources (`list_sources`), Who am I (`whoami`) | Show what Ayda reads and who you are signed in as |

Two tools write, and only when you ask:

| Tool | What it does |
| --- | --- |
| Remember (`remember`) | Saves a decision or commitment you approve as your memory |
| Decide open loop (`decide_open_loop`) | Records your verdict on one of your open loops: done, dismissed or still open |

An installation that connects Shopify or WooCommerce also offers read-only
store tools for orders, sales and stock.

## Try it

- "What did we decide about the payment provider, and when?"
- "Catch me up on what I missed this week."
- "Which of my open loops look done?"

## Disconnect

- In Claude, remove Ayda under **Customize** → **Connectors**.
- In Ayda, open **Connect your agent** and choose **Disconnect** on Claude.

## When something goes wrong

| What you see | What to do |
| --- | --- |
| Claude does not accept your address | Use your Ayda address with `/mcp` at the end, with no slash after it |
| Sign-in fails or says agent access is off | Ask your Ayda admin to switch on **Agent access** |
| Claude does not use Ayda | In the chat, open **+** → **Connectors** and switch Ayda on |
| An answer leaves something out | Ayda shows only records your account can see. Ask your admin if you need access to a source |

## Support and privacy

Email [wynand@aydahq.com](mailto:wynand@aydahq.com). [PRIVACY.md](PRIVACY.md)
says what the connector sends and what your installation keeps.
