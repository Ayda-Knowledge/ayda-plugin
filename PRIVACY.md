# Privacy

Effective 9 December 2026.

This statement covers two things that connect Claude, ChatGPT and Codex to
Ayda:

- **The Ayda connector:** the remote MCP server that each company's Ayda
  installation runs at `https://<installation>/mcp`.
- **The Ayda plugin:** the skills in this repository.

Your company's agreement with AydaHQ covers its installation, and
[Anthropic's privacy policy](https://www.anthropic.com/legal/privacy) covers
Claude, and [OpenAI's privacy policy](https://openai.com/policies/privacy-policy/)
covers ChatGPT and Codex.

## Who holds your data

Each company has its own Ayda installation at its own address. The connector
and the plugin talk only to that installation. Your company decides which
sources the installation reads, who can sign in and what each person can see.
Where AydaHQ hosts an installation for a company, it does so on that
company's behalf.

Neither the connector nor the plugin sends data to AydaHQ or to any other
service, and neither has analytics or tracking.

## What your AI app sends to your installation

When Claude, ChatGPT or Codex calls an Ayda tool, it sends that tool's
arguments, such as your question or a search phrase, to your company's
installation with an access token for your account. The app does not send the
rest of your conversation.

The installation answers only from records your account can see, and cites
each one. To write an answer, the installation sends your question and the
matching evidence to the language model provider that your company set up for
it.

## What your installation keeps

| What | Why | How long |
| --- | --- | --- |
| Access and refresh tokens | To keep you signed in | Until they expire: 30 days unused, or 90 days in all. Disconnecting revokes them at once |
| Your AI app's client registration and a record of your consent | To recognise the app and show what you allowed | Kept after you disconnect, marked as revoked |
| Who asked each question, from which client, when, the outcome, and which records were shown and cited | Your company's audit of who read what | The question text and record IDs expire after 30 days by default; your company can set from 1 to 365 days |
| The tool name, outcome and response time of each request, with no question text and no identity | Diagnostics | 30 days by default; your company can set from 1 to 365 days |
| A memory you approve (`remember`) or your verdict on one of your open loops (`decide_open_loop`) | You asked Ayda to save it | Under your company's retention rules |

Ayda writes to your installation only through those two tools, and only after
you ask. No tool writes to Slack, Google Drive, Gmail, GitHub or any other
source.

## What the plugin stores

The plugin stores no data. Its skills use the connector above, and they write
to Ayda only on your own words:

- `ayda-loop-sweep` records your verdict on one of your open loops.
- `ayda-remember` saves a sentence you approve as your memory.

## Disconnect and delete

- Remove the Ayda connector in Claude under **Customize** → **Connectors**,
  or in ChatGPT under **Plugins**.
- In Ayda, open **Connect your agent** and choose **Disconnect** on the app.
  This revokes its tokens and your consent on your installation.
- To have your data in Ayda erased, ask your company's Ayda admin. An admin
  can erase a person's data from the installation.

## Contact

For a question about this statement, email
[wynand@aydahq.com](mailto:wynand@aydahq.com). Report a security concern
through this repository's
[private vulnerability reporting](https://github.com/Ayda-Knowledge/ayda-plugin/security/advisories/new).
