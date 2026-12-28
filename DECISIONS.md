# Areté decisions

## Shared development

The GitHub repository carries the shared context. Codex reads AGENTS.md and Claude Code imports it from CLAUDE.md. Use a separate checkout or worktree for each concurrent task. A branch and its review describe the exact version under discussion. See AGENTS.md for branch, `sw.js` version and merge rules.

## Preserve revision history

The built-in Maths generator reads prior pack files to keep IDs stable for unchanged questions. Keep those files available during regeneration. For imported questions, inbox.js can replace content on a matching subject and normalised stem. Keep drafts separate from the live inbox until reviewed.

## Brain is an optional view

The prototype uses sample subjects and links. The existing note records have IDs, titles, bodies and timestamps. A folder or revision date may be absent. Use the existing note helpers and avoid assigning sample history to real notes. Keep the current editor available when a graph opens a note.

## Recording changes

For a new decision, record what changed, why and the pull request.
