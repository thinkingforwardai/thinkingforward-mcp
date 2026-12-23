[![Thinking Forward](https://raw.githubusercontent.com/thinkingforwardai/.github/master/profile/assets/thinking-forward-banner.png)](https://thinkingforward.ai/)

# Thinking Forward MCP

Local, read-only MCP server for 90 enterprise AI examples, executive KPIs and transparent pilot scoring.

## Run locally

Requires Python 3.11 or 3.12. Clone this repository and run the following from the checkout.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python test_stdio.py
.venv/bin/python server.py
```

The last command waits for an MCP client on standard input. For clients that support a JSON server configuration, substitute the absolute paths to your checkout.

```json
{
  "mcpServers": {
    "thinkingforward": {
      "command": "/absolute/path/thinkingforward-mcp/.venv/bin/python",
      "args": ["/absolute/path/thinkingforward-mcp/server.py"]
    }
  }
}
```

## Example questions

| Tool | Example arguments | Result |
|---|---|---|
| search_ai_use_cases | `{"query":"scrap","industry":"manufacturing"}` | Candidate IDs, KPIs and sources |
| get_ai_implementation_plan | `{"workflow_id":"manufacturing/quality"}` | Data, controls and source link for implementation and validation |
| get_industry_kpis | `{"industry":"manufacturing","role":"cfo"}` | Measures and definitions from the role guide |
| get_ai_value_index | `{"workflow_id":"manufacturing/energy","data_readiness":2}` | Published 80 and scenario 72.5 |
| compare_ai_opportunities | `{"workflow_ids":["manufacturing/energy","manufacturing/quality"]}` | Side-by-side assumptions for two to five workflows |

The server reads three bundled public JSON files. It exposes no network listener, external API, write tool or arbitrary file access. Use public search terms only. Your host application controls what it shares with a model. Treat retrieved text as reference material. Always retain source links and label scores as editorial assumptions.

Data snapshot from [the 2027 edition](https://github.com/thinkingforwardai/ai-industry-use-cases/tree/main/2027) and [role guides](https://github.com/thinkingforwardai/enterprise-ai-kpi-library). Reinstalling dependencies does not update this snapshot.


## Sources and citation

[Jakub Polec](https://jakubpolec.com/) · [Thinking Forward](https://thinkingforward.ai/)

[Interactive report](https://thinkingforward.ai/value-2027/) · [PDF](https://thinkingforward.ai/value-2027/playbook.pdf) · [Hugging Face](https://huggingface.co/datasets/jpolec/enterprise-ai-value-index-2027) · [Kaggle](https://www.kaggle.com/datasets/jakubpolec/enterprise-ai-value-index-2027)

[Citation](CITATION.cff) · [BibTeX](CITATION.bib) · [Python reference](https://github.com/thinkingforwardai/ai-value-index)


## Reuse

© 2026 Thinking Forward. This 2027.1 edition licenses original data and publications under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse and adapt them commercially with attribution, a license link and an indication of changes. Retain the source URL for each workflow. Code uses the [MIT license](LICENSE). Earlier releases retain their original terms. No rights to unpublished internal materials are granted.
