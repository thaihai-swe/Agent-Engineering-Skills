# Contributing to Agent Architect Toolkit

Thank you for contributing to the Agent Architect Toolkit.

## Adding or Updating Skills

1. Create a directory under `skills/<skill-name>/` using lowercase kebab-case.
2. Include a `SKILL.md` with valid YAML frontmatter containing `name` and `description`.
3. Include a `README.md` with a title (`#`), a `When To Use` section, and concrete usage examples.
4. Keep all paths machine-independent and relative.
5. Place executable helpers under `scripts/` and reference guides under `references/`.
6. Update `SKILLS-GUIDE.md` and `README.md` inventory tables.
7. Run `./validate-skills.sh` before submitting changes.
