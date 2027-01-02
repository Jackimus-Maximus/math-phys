# CM-001 - confirmed worker capabilities

**As of:** 02/01/2027. Read from the authenticated CLIs on the machine the experiment ran on, not
from documentation.

## Claude Code

- **Provider:** Anthropic, through a Claude subscription login.
- **CLI version:** 2.1.358.
- **Reasoning effort levels the CLI accepts:** low, medium, high, xhigh, max.

| Model identifier | Probe at high effort | Model reported by the run |
|------------------|----------------------|---------------------------|
| `claude-sonnet-5-6` | Ran | `claude-sonnet-5-6` |
| `claude-opus-5-6` | Ran | `claude-opus-5-6` |

These are the full model names, not the `sonnet` and `opus` aliases. The structured output of a
headless run names the model that served it and reports tokens, turns and duration. It does not
echo the reasoning effort, so effective effort is **not observable** for Claude runs: the requested
value is recorded and the effective value is marked as such.

## Codex CLI

- **Provider:** OpenAI, through a ChatGPT subscription login.
- **CLI version:** 0.180.0. The experiment began on 0.164.0, whose model catalogue listed neither
  GPT-6.2 Sol nor GPT-6.3 Astra; both appeared after the CLI was updated. The operator had approved
  GPT-6.1 Sol and GPT-6 Astra as substitutes if they stayed unavailable. The substitution was not
  needed and was not used.

| Model identifier | Listed | Reasoning effort levels | Used in CM-001 |
|------------------|--------|-------------------------|----------------|
| `gpt-6.3-astra` | Yes | low, medium, high, xhigh, max, ultra, persistent | Yes |
| `gpt-6.2-astra` | Yes | low, medium, high, xhigh, max, ultra | No |
| `gpt-6.2-sol` | Yes | low, medium, high, xhigh, max, ultra | Yes |
| `gpt-6.1-sol` | Yes | low, medium, high, xhigh, max, ultra | No |
| `gpt-6.1-terra` | Yes | low, medium, high, xhigh, max, ultra | No |
| `gpt-6-astra` | Yes | low, medium, high, xhigh, max, ultra | No |
| `gpt-6-sol` | Yes | low, medium, high, xhigh, max, ultra | No |
| `gpt-6-luna` | Yes | low, medium, high, xhigh, max | No |
| `gpt-5.6-luna` | Yes | low, medium, high, xhigh, max | No |

A probe of `gpt-6.2-sol` at high effort ran. The Codex session record states the model and the
reasoning effort each turn used, so effective effort **is observable** for Codex runs. The event
stream reports token usage; it reports no duration, so duration is the harness's wall-clock time.

## Execution constraints

- Both providers were used through subscriptions, not API keys. Neither CLI reports remaining
  subscription allowance; any limit met during the runs is recorded in [runs.yml](runs.yml).
- Codex's workspace sandbox denies writes outside the worktree, which includes the default `uv`
  cache. Every worker, on both providers, was therefore given a `uv` cache inside its own worktree.
- Headless runs were started with user-level settings, memories, hooks and MCP servers switched
  off, so both providers worked from the repository and the brief alone.
- Model identifiers are pinned as far as the CLIs allow. Neither provider publishes a dated
  snapshot identifier for these models through its CLI, so a provider-side change behind the same
  identifier cannot be ruled out.
