# Contributing to Agent Architect Toolkit

Thank you for considering a contribution to the Agent Architect Toolkit! This project provides reusable, portable workflow skills for AI coding agents.

## How to Contribute

1. Fork the repository.
2. Add or update a skill in its own directory.
3. Each skill must have a valid `SKILL.md` with:
   - `name` and `description` frontmatter.
   - Clear "when to use" and "when not to use" guidance.
   - Step-by-step procedural instructions.
   - Self-contained references and scripts.
4. Ensure all paths are relative and machine-independent.
5. Ensure the skill does not introduce overlapping behavior with existing skills.
6. Run `./validate-skills.sh` to check formatting and portability.
7. Run any applicable diagram or validation scripts.
8. Update `SKILLS-GUIDE.md` with the new skill's entry across the inventory, selection algorithm, how-to section, output conventions, and cheat sheet.
9. Submit a pull request with a clear title and description.

## Code of Conduct

Be respectful and constructive. This project values collaboration, inclusivity, and technical quality.
