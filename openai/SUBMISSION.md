# Submit Ayda to OpenAI's Plugin Directory

This directory holds the package that lists Ayda in OpenAI's plugin directory
for ChatGPT and Codex. Each company runs its own Ayda installation, so the
package is a **plugin template**: the member enters their company's address,
and the template's URL pattern checks it.

| File | Holds |
| --- | --- |
| [`plugin.json`](plugin.json) | Listing, interface, review test cases and release notes ([Agent Plugins](https://agent-plugins.org) 1.0.0 with the `com.openai` extension) |
| [`mcp.json`](mcp.json) | The one remote MCP server: URL pattern `https://{company}.aydahq.com/mcp`, example URL `https://try.aydahq.com/mcp`, CIMD sign-in |
| [`assets/logo.png`](assets/logo.png) | The Ayda symbol from the logo kit, 2000 by 2000 pixels |

The build adds every skill from [`plugin/skills/`](../plugin/skills/), so both
directories ship the same skills. `ayda-guide` is the onboarding skill.

## Build

```bash
scripts/build-openai-plugin.sh
```

It stages the package, runs [`check-openai-plugin.py`](../scripts/check-openai-plugin.py)
and writes `dist/ayda-openai-<version>.zip`. The check covers the rules that
OpenAI's submission page states: the files the manifest names exist, the
review has five positive and three negative cases, the listing fits its
limits, and the example URL matches the URL pattern.

`plugin.json` validates against the published Agent Plugins schema.
`mcp.json` does not: the 1.0.0 schema allows no `extensions` key on a server,
and OpenAI's own template example puts `urlTemplates` there. The package
follows OpenAI's example, because OpenAI's upload validator decides.

## Before Submission

| Blocker | Owner | State |
| --- | --- | --- |
| Template access: "We only support plugin templates for trusted developers with whom we have an established relationship" | AydaHQ asks OpenAI | Not asked |
| `https://aydahq.com/terms`, a terms of service page | AydaHQ decides the terms; core `landing/` publishes them | Missing (404) |
| `https://aydahq.com/docs/chatgpt`, a connection guide with `#before-you-start` and `#support` sections | Core `landing/` | Missing (404) |
| Domain verification: the portal's token as plain text at `https://aydahq.com/.well-known/openai-apps-challenge` or on `try.aydahq.com` | The token comes from the portal; core `landing/` serves the file | Needs the token |
| Demo recording URL, required for MCP review | A person records it ("Demo Recording" below) | Not recorded |
| Reviewer account on Sandbox, with password sign-in and no MFA | Sandbox owner | Not created |

## Open Questions for OpenAI

- **Sign-in mode:** the template example uses `dcr`; the docs do not say
  whether a template may use `cimd`. Ayda supports both. Switch
  `client.mode` to `dcr` if the upload rejects `cimd`.
- **Domain verification:** the page for templates says that OpenAI does not
  connect to the example URL during review, while the submission flow verifies
  the MCP host before its scan. Ask which host to verify for a template.
- **Countries:** `publication.countries` is left out. Ask whether that
  means every country, and whether any region is excluded.

## Portal Steps

An organisation owner, or a member with Apps Management write access, does
these on the OpenAI Platform after identity verification:

1. Choose the verified developer identity; the directory shows its name.
2. Upload `dist/ayda-openai-<version>.zip` and resolve each finding.
3. In **Connect MCP server**, host the challenge token, then verify.
4. In **Review details**, enter the reviewer account (below). The ZIP
   cannot carry it: the upload rejects `test_credentials`.
5. Add the demo recording URL, check the test cases, and submit.

## Reviewer Account

Reviewers use the Sandbox installation at `https://try.aydahq.com/mcp`, which
holds an invented company (Brightwell). The account must work at once,
with no MFA, email code, magic link or private network.

1. In Studio, **Settings → Sign-in**, switch password sign-in on.
2. Invite a reviewer address and set its password.
3. Sandbox deactivates a guest three days after access was last granted:
   grant access again close to the review date, and again if the review
   runs longer.

## Test Cases

`plugin.json` holds five positive and three negative cases. Each positive
case names a fact that the Sandbox records hold, so a reviewer can check
the answer:

| Case | Sandbox evidence |
| --- | --- |
| Kestrel renewal | Tom Fischer's #kestrel post, 17 November 2026: renewed for another two years |
| Leadership notes list | The "Leadership meeting notes, week N" documents in Google Drive |
| Week 6 decision | "Leadership meeting notes, week 6": a temporary support agent from an agency for four weeks, owned by Emma Clarke |
| Open loops | The reviewer's own loops; an empty list is a correct result |
| Remember | The saved sentence, kept as the reviewer's own record |

Run each prompt against Sandbox before submission and update a case whose
data has changed.

## Demo Recording

Record ChatGPT, signed in to Sandbox, for two to three minutes:

1. Add Ayda, enter `https://try.aydahq.com/mcp`, and sign in.
2. Ask the Kestrel renewal question and open a citation.
3. Ask for the week 6 decision.
4. Ask what you owe people.
5. Ask Ayda to remember a sentence.
6. Ask a general question and show that Ayda is not called.
