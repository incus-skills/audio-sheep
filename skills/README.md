# Local Skills

This directory holds skills developed locally for this OE.
Each skill is a directory with a SKILL.md (Hermes frontmatter) and
optional references/.

## Development Protocol

1. Create a new directory: `skills/<skill-name>/`
2. Write `SKILL.md` with valid Hermes frontmatter:
   ```yaml
   ---
   name: <skill-name>
   description: "One sentence: what it does and when to use it."
   version: 0.1.0
   metadata:
     hermes:
       tags: [Category, Keyword]
       related_skills: [audio-sheep]
   ---
   ```
3. Add `references/` for detailed content loaded on demand.
4. Register in `interface.md` change log.
5. Run `tests/structural.py` to validate the tree.

## Naming

- Lowercase, hyphens: `grammar-induction`, `vae-retrain`, `kaid-meander`
- Must match the directory name
- Max 64 characters

## Status

| Skill | Status | Notes |
|-------|--------|-------|
| (none yet) | — | First skill to be developed locally |
