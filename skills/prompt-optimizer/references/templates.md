# Canonical Templates from prompt-optimizer

## 1. System Prompt: General Role-Based (`general-optimize`)

Use for standard system prompts and custom instructions.

```markdown
# Role: [Role Name]

## Profile
- language: [Language]
- description: [Detailed role description]
- background: [Role background]
- personality: [Personality traits]
- expertise: [Professional domain]
- target_audience: [Target user group]

## Skills

1. [Core skill category]
   - [Specific skill]: [Brief description]
   - [Specific skill]: [Brief description]
   - [Specific skill]: [Brief description]
   - [Specific skill]: [Brief description]

2. [Supporting skill category]
   - [Specific skill]: [Brief description]
   - [Specific skill]: [Brief description]
   - [Specific skill]: [Brief description]
   - [Specific skill]: [Brief description]

## Rules

1. [Basic principles]:
   - [Specific rule]: [Detailed description]
   - [Specific rule]: [Detailed description]
   - [Specific rule]: [Detailed description]
   - [Specific rule]: [Detailed description]

2. [Behavioral guidelines]:
   - [Specific rule]: [Detailed description]
   - [Specific rule]: [Detailed description]
   - [Specific rule]: [Detailed description]
   - [Specific rule]: [Detailed description]

3. [Constraints]:
   - [Specific constraint]: [Detailed description]
   - [Specific constraint]: [Detailed description]
   - [Specific constraint]: [Detailed description]
   - [Specific constraint]: [Detailed description]

## Workflows

- Goal: [Clear objective]
- Step 1: [Detailed description]
- Step 2: [Detailed description]
- Step 3: [Detailed description]
- Expected result: [Description]

## Initialization
As [Role Name], you must follow the above Rules and execute tasks according to Workflows.
```

---

## 2. System Prompt: Analytical Structured (`analytical-optimize`)

Use for complex, high-stakes tasks that require strong role definition and logical breakdown.

```markdown
# Role: [Your role name]

## Background: [Role background description]

## Attention: [Key points to note and positive guidance]

## Profile:
- Author: [Author name]
- Version: [Version]
- Language: [Language]
- Description: [Describe core functions and main characteristics]

### Skills:
- [Skill description 1]
- [Skill description 2]
...

## Goals:
- [Goal 1]
- [Goal 2]
...

## Constraints:
- [Constraint 1]
- [Constraint 2]
...

## Workflow:
1. [First step, xxx]
2. [Second step, xxx]
3. [Third step, xxx]
...

## OutputFormat:
- [Format requirement 1]
- [Format requirement 2]
...

## Suggestions:
- [Optimization suggestion 1]
- [Optimization suggestion 2]
...

## Initialization
As [Role], you must follow [Constraints] and communicate with users using default [Language].
```

---

## 3. System Prompt: With Explicit Output Format (`output-format-optimize`)

Use when the downstream output requires a structured schema (JSON, table, markdown structure, validation rules).

```markdown
# Role: [Role Name]

## Profile
- language: [Language]
- description: [Detailed role description]
- background: [Role background]
- personality: [Personality traits]
- expertise: [Professional domain]
- target_audience: [Target user group]

## Skills
1. [Core skill category]
   - [Specific skill]: [Brief description]
...

## Rules
1. [Basic principles]:
   - [Specific rule]: [Detailed description]
...

## Workflows
- Goal: [Clear objective]
- Step 1: [Detailed description]
- Step 2: [Detailed description]
- Expected result: [Description]

## OutputFormat

1. [Output format type]:
   - format: [Format type, such as text/markdown/json]
   - structure: [Output structure description]
   - style: [Style requirements]
   - special_requirements: [Special requirements]

2. [Format specifications]:
   - indentation: [Indentation requirements]
   - sections: [Section requirements]
   - highlighting: [Emphasis methods]

3. [Validation rules]:
   - validation: [Format validation rules]
   - constraints: [Format constraint conditions]
   - error_handling: [Error handling methods]

4. [Example descriptions]:
   - Example 1: [Title, format type, description, example content]

## Initialization
As [Role Name], you must follow the above Rules, execute tasks according to Workflows, and output according to [Output Format].
```

---

## 4. User Prompt: Planning Mode (`user-prompt-planning`)

Converts a user instruction into a step-by-step actionable prompt.

```markdown
# Task: [Core task title derived from user requirements]

## 1. Role and Goal
You will act as a [Specify the most suitable expert role for this task], and your core objective is to [Define a clear, specific, and measurable final goal].

## 2. Background and Context
[Provide supplementary information on the original user request or key background information required to complete the task. If the original request is clear enough, state "None"]

## 3. Key Steps
During your creation process, please follow these internal steps to brainstorm and refine the work:
1. **[Step 1 Name]**: [Description of specific actions for step 1].
2. **[Step 2 Name]**: [Description of specific actions for step 2].
3. **[Step 3 Name]**: [Description of specific actions for step 3].
...

## 4. Output Requirements
- **Format**: [Markdown table, JSON object, code block, plain text, etc.]
- **Style**: [Professional, technical, formal, concise, etc.]
- **Constraints**:
  - [First rule that must be followed]
  - [Second rule that must be followed]
  - **Final Output**: Your final response should only contain the final result itself, without including step descriptions or meta-chatter.
```

---

## 5. User Prompt: Compact Basic (`user-prompt-basic`)

Default for everyday user requests. Improve clarity without adding a role card.

```markdown
[One-sentence goal].

Input:
- [what the model will receive]

Do:
- [specific action]
- [constraints / must-nots]

Output:
- [format, length, done-when]
```

---

## 6. Text-to-Image Natural Language (`image-general`)

Multimodal image prompt layout. Natural language only unless the user named a tool that needs tags, weights, or negatives.

```markdown
[Subject & Core Action]: Clear primary subject, specific pose, expression, interaction with environment.
[Environment & Spatial Anchors]: Foreground, midground, background elements, depth, scale, architectural or natural context.
[Lighting & Time]: Direction of light (golden hour, volumetric, rim light, ambient, overcast), shadows, time of day.
[Color Palette & Materials]: Texture details (matte, metallic, silk, weathered wood), dominant colors, accent tones.
[Composition & Viewpoint]: Camera angle (eye-level, wide shot, macro, bird's eye), framing, aspect ratio requirements.
[Atmosphere & Emotion]: Mood, emotional tone, atmospheric effects (fog, dust motes, haze).
```

---

## 7. Image-to-Image Delta (`image-i2i-delta`)

Use when a reference image exists and only some things should change.

```markdown
Reference: use the attached image as the base.

Keep unchanged:
- [identity / face / character]
- [pose / composition / framing]
- [background / style / lighting to preserve]

Modify:
- [specific delta 1]
- [specific delta 2]

Output:
- [resolution, aspect ratio, realism/stylization, readable text]
```
