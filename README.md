# Skills

**English** · [中文](README.zh-CN.md)

Working methods and skills from Comet815. They were not designed as a taxonomy. Each was shaped by work that had to be done correctly: clarify at the intake, execute in slices, have someone other than the producer verify the result, and count what is claimed before calling it a fact.

The shared reasoning is in the methodology: [English](docs/methodology.en.md) · [中文（定稿）](docs/methodology.zh-CN.md). The methodology is fully bilingual. Where the two texts differ, the Chinese text governs.

## Skills

Each directory under `skills/` is one skill: a `SKILL.md` with YAML frontmatter (`name`, `description`) and the instructions. Skills keep the language they were written in; the methodology is the text that is fully bilingual.

| Skill | What it does | Author / credit | License |
|---|---|---|---|
| [`joe-workflow`](skills/joe-workflow/SKILL.md) | Clarify, execute, verify: a two-track workflow for delegated work. Low-risk, reversible work runs light; heavy work gets the full intake. | Comet815 (in-house) | MIT |
| [`enough-trigger`](skills/enough-trigger/SKILL.md) | 够用 · Enough Trigger (E.T.): a restraint check for coding agents at three moments — before starting, while writing, and before delivery. Validation, explicit requirements, and evidence costs are protected. | Comet815 (in-house) | MIT |
| [`agent-toothbrush`](skills/agent-toothbrush/SKILL.md) | agent牙刷: a de-AI-flavour pass for Chinese prose. Finds stock patterns, grades them, rewrites only inside a whitelist, and retests. | Comet815 (in-house) | MIT |
| [`ito-code`](skills/ito-code/SKILL.md) | ito code（糸）: deterministic video from frontend code. The skill comes with a [runnable package](skills/ito-code/README.md): template, renderer, examples, and acceptance checklist. | Comet815 (in-house) | MIT |
| [`verify-live-claims`](skills/verify-live-claims/SKILL.md) | Check a changing or second-hand claim at its live primary source before asserting it; mark what cannot be reached unverified. | Comet815 (in-house) | MIT |
| [`delegated-submission-integrity`](skills/delegated-submission-integrity/SKILL.md) | Freeze an approved package, submit exactly that when someone or something else sends it, then verify the target record against the package before reporting success. | Comet815 (in-house) | MIT |
| [`multi-surface-string-sweep`](skills/multi-surface-string-sweep/SKILL.md) | Removing or renaming a string? Enumerate every surface it can live on, change each, then search again and count what remains. | Comet815 (in-house) | MIT |
| [`untrusted-attachment-inspection`](skills/untrusted-attachment-inspection/SKILL.md) | Download an untrusted attachment without opening it; inspect it offline as text, report what it is, and keep it away from the user's normal environment. | Comet815 (in-house) | MIT |
| [`pixel-art-sprite-frames`](skills/pixel-art-sprite-frames/SKILL.md) | Produce or verify pixel-art sprite frames: integer-multiple scaling only, real frame files checked visually against measured geometry, with the project's own pixel rules kept as settings. | Comet815 (in-house) | MIT |

All nine entries are original Comet815 material, produced in-house under Joe's direction with human and AI collaborators. They are not translations or adaptations of third-party skill texts. No upstream skill is bundled here.

## License

Original contents of this repository are licensed under the MIT License, © 2026 Comet815. See [LICENSE](LICENSE). The third-party projects credited below are not part of this repository and remain under their own licenses and ownership.

## Credits: inspiration and sources

These are the only upstream projects we list as intellectual inspiration. No upstream instructions, templates, code, examples, rule catalogues, or metrics are included.

- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) — MIT. Its restraint-first approach to coding agents inspired `enough-trigger`. Enough Trigger is original text built around our own three moments of intervention; it does not reproduce the upstream rules or wording.
- [sarpstar/cinecode](https://github.com/sarpstar/cinecode) — MIT. Shares the broad idea of making films with code with `ito-code`. The method and runnable package here were written from our own pipeline and delivery records; no upstream text, template, or implementation is included.
- [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) — CC BY-NC 4.0. Inspired only the functional direction of `agent-toothbrush`: check, grade, rewrite, retest. Its text, examples, metrics, taxonomy, and rule names are not reproduced here, and the upstream is not part of this repository.

## Related work: AuditX

AuditX asks the same question in code review: can a conclusion be checked independently of the person who produced it? This repository and the public AuditX tools are separate projects from the same team.

- [auditx-verifier](https://github.com/Comet815/auditx-verifier) — an independent verifier for signed, hash-chained review ledgers.
- [auditx-ocr-bridge](https://github.com/Comet815/auditx-ocr-bridge) — turns OCR review output into verifiable review-ledger events.
