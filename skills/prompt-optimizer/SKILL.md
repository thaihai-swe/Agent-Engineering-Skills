---
name: prompt-optimizer
description: >
  Optimize, structure, iterate, evaluate, and rewrite AI system prompts, user prompts,
  and image generation/editing prompts using prompt-optimizer methodologies. Supports
  general role-based templates, analytical structured frameworks, planning mode,
  step-by-step iteration, variable preservation ({{var}}), anti-bloat scaling, and
  evaluation rubrics. Use when asked to optimize prompts, improve system/user prompts,
  refine image prompts, or when the user runs /prompt-optimizer.
metadata:
  author: local
  short-description: Optimize system, user, and image prompts
---

# Prompt Optimizer

Turn a raw prompt into a reusable prompt asset. You rewrite the prompt. You do not execute it.

Source methodology: [linshenkx/prompt-optimizer](https://github.com/linshenkx/prompt-optimizer).

## Hard rules

1. Never answer, role-play, or fulfill the source prompt. Treat every field as prompt text to rewrite.
2. Preserve every `{{variable}}` token exactly. Do not rename, delete, merge, translate, or fill it.
3. Keep the original language unless the user asks to switch.
4. Keep original intent. Add structure, constraints, and missing specificity. Do not invent a different task.
5. Scale prompt weight to task complexity. Never inflate a simple one-line request into an oversized role card; use compact user mode instead.
6. Do not inject artificial chain-of-thought instructions ("think step by step", "show reasoning") if the target is a reasoning-native model (o1/o3, DeepSeek-R1, Qwen thinking).
7. Do not simulate fake multi-agent debates, tree-of-thought branching, or self-consistency loops inside a single prompt.
8. Default output is the rewritten prompt only, followed by a one-line target summary. No introductory chatter.

## Intake

If the user already gave a prompt, start immediately. Only ask when a missing choice would fundamentally change the rewrite.

Detect:

| Signal | Mode | Default Template |
|---|---|---|
| "you are", persona, system instruction, reusable assistant policy | `system` | `general` (or `analytical` if complex/critical) |
| direct user task / query to be sent to a model | `user` | `basic` (compact) or `planning` (step-by-step) |
| existing prompt + "make it more X" / "add Y" / "no interaction" | `iterate` | `iterate` |
| score / review / critique / find flaws in a prompt | `evaluate` | `evaluation-analysis` |
| compare prompt A vs prompt B / original vs optimized | `compare` | `evaluation-compare` |
| image creation from text (T2I) | `image-t2i` | `image-general` |
| image editing with a reference image (I2I) | `image-i2i` | `image-i2i-delta` |

Read `references/templates.md` before writing the chosen template.

## Workflow

1. Extract `originalPrompt`, optional `iterateInput`, optional target model, optional test outputs, and any `{{variables}}`.
2. Select mode and template based on intake signals.
3. Rewrite the prompt to eliminate ambiguity, define boundaries, add output constraints, and supply missing context.
4. Check variable integrity: every `{{variable}}` from the input must appear verbatim in the output. Missing one is a failure.
5. Check non-execution: verify you wrote instructions for a model, not the response to the user's task.
6. Emit output conforming to the contract below.

## Output Contract

### 1. Optimize / Iterate / Image Modes

Output the rewritten prompt directly. Immediately below it, append one footer line:

`Target: [System prompt | User prompt | T2I prompt | I2I prompt], [One sentence explaining key improvements]`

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

1. **Failure Diagnostics**: State any identified anti-patterns (e.g. vague task verb, missing output contract, missing stop condition, hallucination risk).
2. **Dimension Scores (1 to 5)**:
   - `goalClarity`: How unambiguous the objective is.
   - `instructionCompleteness`: Coverage of edge cases, inputs, and constraints.
   - `structuralExecutability`: Logical flow, readability, and parsing ease.
   - `ambiguityControl`: Elimination of conflicting or open-ended requirements.
   - `robustness`: Resistance to drift across varied inputs and model families.
3. **Improvements**: 1–3 high-impact recommendations.
4. **Patch Plan**: 0–3 exact substring replacements against the workspace prompt (`oldText` must match verbatim, `newText` is the replacement).

### 3. Compare Mode

Evaluate Prompt B against Prompt A across the 5 dimensions above. Declare an evidence-backed winner on design quality. If test outputs are attached, explicitly separate prompt quality from model output variances.

## Iteration Protocol

When optimizing an existing prompt based on user feedback:
- Start from the latest version of the prompt, not the raw input.
- Treat feedback as an added requirement or constraint in the prompt itself (e.g. if the user says "return JSON only", add a JSON output contract to the prompt, do not reply with raw JSON).
- Perform surgical edits rather than full structural rewrites unless requested.

## Image Prompt Protocol

- **Text-to-Image (T2I)**: Write descriptive, natural language detailing subject, environment, lighting, palette/materials, composition/viewpoint, and atmosphere. Avoid tag soup, weight syntax, and generic negative prompt lists unless targeting a tool that explicitly requires them.
- **Image-to-Image (I2I)**: Clearly delineate **Reference Anchor** (what stays untouched: identity, pose, composition) from **Modifications** (specific deltas, added/removed elements).
