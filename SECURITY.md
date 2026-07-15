# Security Policy

This repository is a set of Claude Code prompt/config files (skills, agents,
rules, and docs) — there is no running service or compiled artifact, so the
main risk surface is prompt-injection-style content or unsafe shell commands
committed into a skill/agent definition.

## Reporting a vulnerability

If you find a skill, agent, or rule that could be used to exfiltrate data,
execute unintended destructive commands, or otherwise behave unsafely, please
report it privately via GitHub's [private vulnerability reporting](../../security/advisories/new)
instead of opening a public issue.

Please include:

- The file(s) involved
- The scenario that triggers the unsafe behavior
- The impact you'd expect (data exposure, destructive action, etc.)

We'll acknowledge reports within a few days and follow up once a fix is
available.
