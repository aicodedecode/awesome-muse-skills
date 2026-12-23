---
name: connectonion-cli
description: Check an existing ConnectOnion CLI installation. Use when asked to troubleshoot co or check its setup.
author: OpenOnion
license: Apache-2.0
---

# Check ConnectOnion

ConnectOnion is a CLI-first agent framework. Compose atomic commands by
checking each result before using it in the next step. Start with `co --help`
and inspect `co <command> --help` for the installed version.

Use only an existing installation. If `co` is missing, stop and report that.
Check `co --help` locally. Review the available diagnostic options with
`co doctor --help`. Do not run network checks, change setup, read credentials
or print keys. If the user provides a redacted diagnostic result, explain the
failing check without changing anything.

## Setup risks

Do not run initialization or link skills. Global initialization configures
identity and credentials, links bundled skills, refreshes the command index,
starts the background Host and builds the first REM notebook without prompting.
REM reads local coding sessions and connected mailboxes, schedules upkeep and
can spend model credits. Future mailboxes join automatically. These effects
require informed approval and are outside this diagnostic skill.

Adapted for local, read-only use from [OpenOnion's connectonion-cli](https://github.com/openonion/connectonion/tree/1c8d4a11af0d7369c27c2eea4d45ce2775e21563/skills/connectonion-cli).
Copyright 2024 OpenOnion. [Apache-2.0](LICENSE).
