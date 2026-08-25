# Prompt Optimizer Skill

Optimize, structure, iterate, evaluate, and rewrite AI system prompts, user prompts, and image generation/editing prompts using prompt-optimizer methodologies. Supports general role-based templates, analytical structured frameworks, planning mode, step-by-step iteration, variable preservation ({{var}}), anti-bloat scaling, and evaluation rubrics.

## When To Use

Use this skill when you need to:

- Turn a raw prompt into a reusable, well-structured prompt asset.
- Improve an existing system prompt with clear roles, rules, workflows, and output contracts.
- Rewrite a user prompt into a compact basic or detailed planning format.
- Refine an image generation prompt (text-to-image or image-to-image delta).
- Iterate on an existing prompt based on feedback or test results.
- Evaluate a prompt's quality across goal clarity, instruction completeness, structural executability, ambiguity control, and robustness.
- Compare two prompts and declare an evidence-backed winner.

**Do not use for:** Executing the prompt itself. This skill rewrites prompts; it does not run them. Use [coding-rules-generator](../coding-rules-generator/README.md) for project coding standards or [design-patterns](../design-patterns/README.md) for GoF pattern analysis.

## Intake Modes & Default Templates

| Signal | Mode | Default Template |
| --- | --- | --- |
| "you are", persona, system instruction, reusable assistant policy | `system` | `general` (or `analytical` if complex/critical) |
| direct user task / query to be sent to a model | `user` | `basic` (compact) or `planning` (step-by-step) |
| existing prompt + "make it more X" / "add Y" / "no interaction" | `iterate` | `iterate` |
| score / review / critique / find flaws in a prompt | `evaluate` | `evaluation-analysis` |
| compare prompt A vs prompt B / original vs optimized | `compare` | `evaluation-compare` |
| image creation from text (T2I) | `image-t2i` | `image-general` |
| image editing with a reference image (I2I) | `image-i2i` | `image-i2i-delta` |

Read `references/templates.md` before writing the chosen template.

## Canonical Templates

All templates are defined in `references/templates.md`:

1. **General Role-Based** (`general-optimize`) — Standard system prompts and custom instructions.
2. **Analytical Structured** (`analytical-optimize`) — Complex, high-stakes tasks requiring strong role definition and logical breakdown.
3. **With Explicit Output Format** (`output-format-optimize`) — When downstream output requires a structured schema (JSON, table, markdown, validation rules).
4. **User Prompt: Planning Mode** (`user-prompt-planning`) — Converts a user instruction into a step-by-step actionable prompt.
5. **User Prompt: Compact Basic** (`user-prompt-basic`) — Default for everyday user requests; improves clarity without adding a role card.
6. **Text-to-Image Natural Language** (`image-general`) — Multimodal image prompt layout in natural language.
7. **Image-to-Image Delta** (`image-i2i-delta`) — When a reference image exists and only some things should change.

## Hard Rules

1. **Never execute** — Never answer, role-play, or fulfill the source prompt. Treat every field as prompt text to rewrite.
2. **Preserve variables** — Keep every `{{variable}}` token exactly. Do not rename, delete, merge, translate, or fill it.
3. **Keep language** — Keep the original language unless the user asks to switch.
4. **Keep intent** — Add structure, constraints, and missing specificity. Do not invent a different task.
5. **Anti-bloat** — Scale prompt weight to task complexity. Never inflate a simple one-line request into an oversized role card; use compact user mode instead.
6. **No fake reasoning** — Do not inject artificial chain-of-thought instructions ("think step by step", "show reasoning") if the target is a reasoning-native model (o1/o3, DeepSeek-R1, Qwen thinking).
7. **No fake multi-agent** — Do not simulate fake multi-agent debates, tree-of-thought branching, or self-consistency loops inside a single prompt.
8. **Output contract** — Default output is the rewritten prompt only, followed by a one-line target summary. No introductory chatter.

## Iteration Protocol

When optimizing an existing prompt based on user feedback:
- Start from the latest version of the prompt, not the raw input.
- Treat feedback as an added requirement or constraint in the prompt itself (e.g., if the user says "return JSON only", add a JSON output contract to the prompt, do not reply with raw JSON).
- Perform surgical edits rather than full structural rewrites unless requested.

## Image Prompt Protocol

- **Text-to-Image (T2I):** Write descriptive, natural language detailing subject, environment, lighting, palette/materials, composition/viewpoint, and atmosphere. Avoid tag soup, weight syntax, and generic negative prompt lists unless targeting a tool that explicitly requires them.
- **Image-to-Image (I2I):** Clearly delineate **Reference Anchor** (what stays untouched: identity, pose, composition) from **Modifications** (specific deltas, added/removed elements).

## Step-by-Step Flow

1. Extract `originalPrompt`, optional `iterateInput`, optional target model, optional test outputs, and any `{{variables}}`.
2. Select mode and template based on intake signals.
3. Rewrite the prompt to eliminate ambiguity, define boundaries, add output constraints, and supply missing context.
4. Check variable integrity: every `{{variable}}` from the input must appear verbatim in the output. Missing one is a failure.
5. Check non-execution: verify you wrote instructions for a model, not the response to the user's task.
6. Emit output conforming to the contract below.

## Output Contract

### 1. Optimize / Iterate / Image Modes

Output the rewritten prompt directly. Immediately below it, append one footer line:

```
Target: [System prompt | User prompt | T2I prompt | I2I prompt], [One sentence explaining key improvements]
```

If this is an interactive run and the user did not say "prompt only", you may optionally append a concise appendix below the target line:

```markdown
## Changes
- ...

## Residual risks
- ...

## Suggested next iterate
- ...
```

Keep the appendix brief (max 4 bullets per section). Never place it above the prompt.

### 2. Evaluate Mode (Quality Scoring & Diagnosis)

Evaluate the prompt as a **design specification**, not by executing it.

1. **Failure Diagnostics:** State any identified anti-patterns (e.g., vague task verb, missing output contract, missing stop condition, hallucination risk).
2. **Dimension Scores (1 to 5):**
   - `goalClarity`: How unambiguous the objective is.
   - `instructionCompleteness`: Coverage of edge cases, inputs, and constraints.
   - `structuralExecutability`: Logical flow, readability, and parsing ease.
   - `ambiguityControl`: Elimination of conflicting or open-ended requirements.
   - `robustness`: Resistance to drift across varied inputs and model families.
3. **Improvements:** 1–3 high-impact recommendations.
4. **Patch Plan:** 0–3 exact substring replacements against the workspace prompt (`oldText` must match verbatim, `newText` is the replacement).

### 3. Compare Mode

Evaluate Prompt B against Prompt A across the 5 dimensions above. Declare an evidence-backed winner on design quality. If test outputs are attached, explicitly separate prompt quality from model output variances.

## Example Usage

**Optimize a system prompt:**
> *"Use prompt-optimizer to rewrite this system prompt into a structured role with rules and workflows."*

**Convert a user task into a planning prompt:**
> *"Use prompt-optimizer to turn this request into a step-by-step planning prompt."*

**Improve an image generation prompt:**
> *"Use prompt-optimizer to refine this image prompt for Midjourney."*

**Evaluate prompt quality:**
> *"Use prompt-optimizer in evaluate mode to score this prompt and suggest improvements."*

**Compare two prompts:**
> *"Use prompt-optimizer in compare mode to decide which prompt is better designed."*

**Iterate on feedback:**
> *"Use prompt-optimizer to iterate: 'add JSON output format and remove the reasoning steps'."*

## Available Context

- `references/templates.md` — All canonical templates with full examples.

See the [Agent Architect Toolkit Skills Guide](../../SKILLS-GUIDE.md) for complete details.