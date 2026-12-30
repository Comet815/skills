---
name: multi-surface-string-sweep
description: >-
  Sweep every surface when removing a string. Use when a name, term or string must be removed, renamed or no longer used in public material: enumerate every surface it can live on first (files, live pages, profiles, documents, history), change each one, then search again and prove the count of remaining hits.
---

# Sweep Every Surface When Removing a String

## List every surface before you edit

- Treat a request to remove, rename, or stop naming a string in public material as a sweep across surfaces, not as a single edit.

- Write the list of surfaces before you change anything, and include local files, repositories, homepages, profiles, portfolios, experience descriptions, documents, and any other place the string could appear.

- Ask the user when you cannot tell whether a place counts as public or whether a place belongs in the list.

- Keep a surface on the list as unchecked when you cannot open it, and never count an unchecked surface as clear.

- Include version history in the surface list for any repository or versioned document. Prior commits, prior versions, commit messages and diffs are surfaces, and a clean current file does not clear them.

- When the user sends a screenshot with a fix request, read what the screenshot itself shows first and name the page, list or commit it points at before you check the current state. A screenshot showing a removal commit points at the version before that commit, so check that prior version instead of reporting the current file clean.

## Search each surface for the string

- Search every listed surface for the exact string and for its common variants, such as a translation or a shortened form, before you edit.

- Read each file that contains a hit in full, and open each live platform page in a browser when a file search cannot reach it.

- Record the hits you found beside each surface so the later re-search can check the same places again.

- Search the history itself for the string, such as with a pickaxe search over all commits or by reading the version before the removal commit, and record that result beside the current file result. After a history rewrite, name any residue you cannot clear, such as old commits still reachable by hash until the host collects them.

## Edit and re-search before you claim done

- Edit every hit on the list and leave no listed surface unedited without naming it as remaining work.

- Re-search every listed surface after the edits and read back each changed file and each changed live page.

- Report the sweep as done only when the re-search shows zero hits on every surface you could open and no residue or unchecked surface remains. When residue remains, such as old commits still reachable by hash, report the sweep as done except for that named residue instead of calling it fully done.

- Name every surface you searched and the re-search result in your report, and name any surface that is still unchecked or still contains the string.


## Alternatives for better results

- Ask the user for the full list of public places when the string is a name or a brand that could appear in places you cannot see.

- Fix one surface at a time and re-search it at once when the full list is long, rather than editing everything and checking only at the end.
