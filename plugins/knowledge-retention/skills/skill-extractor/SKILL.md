---
name: skill-extractor
description: Extract or improve a reusable engineering skill from explicitly requested, verified session lessons; locate an existing owner before adding another skill. For a new workflow designed from a requested job, use create-agent-skill.
allowed-tools:
- Read
- Write
- Glob
- Grep
- WebSearch
- AskUserQuestion
---

> **Xué rán hòu zhī bù zú, jiào rán hòu zhī kùn** — 学然后知不足，教然后知困

Remove session-specific details, then see whether a new reader can repeat the useful decision.

# Skill Extractor

Extracts reusable knowledge from work sessions and saves it as a portable agent skill.

For a new or substantially revised workflow designed from a requested task rather than a verified session lesson, use [create-agent-skill](../create-agent-skill/SKILL.md) instead. An extraction still checks the existing owner before creating another skill.

## When to Use

- Just solved a non-obvious problem through investigation
- Discovered a workaround that required trial-and-error
- Found a debugging technique that would help in similar situations
- Learned a project-specific pattern worth preserving
- Fixed an error where the root cause wasn't immediately apparent

## When NOT to Use

- Simple documentation lookups (just bookmark the docs)
- Trivial fixes (typos, obvious errors)
- One-off project-specific configurations
- Knowledge that's already well-documented elsewhere
- Unverified solutions (wait until it actually works)

## Finding Extraction Candidates

Use these prompts to identify knowledge worth extracting:

- "What did I just learn that wasn't obvious before starting?"
- "If I faced this exact problem again, what would I wish I knew?"
- "What error message or symptom led me here, and what was the actual cause?"
- "Is this pattern specific to this project, or would it help in similar projects?"
- "What would I tell a colleague who hits this same issue?"

If you can't answer at least two of these with something non-trivial, it's probably not worth extracting.

## Command

```
/skill-extractor [--project] [context hint]
```

- Default: use the requested collection or the active host’s established skill directory; preserve existing discovery conventions.
- `--project`: saves to `.agents/skills/[name]/SKILL.md`
- Context hint helps focus extraction (e.g., `/skill-extractor the cyclic data DoS fix`)

## Extraction Process

### Step 0: Check for Existing Skills

Before creating a new skill, search for existing ones that might cover the same ground:

```bash
# Check user skills
ls <active-host-skill-directory>/

# Check project skills
ls .agents/skills/

# Search by keyword
rg "keyword" <active-host-skill-directory>/ .agents/skills/
```

If a related skill exists, consider **updating it** instead of creating a new one. See [skill-lifecycle.md](references/skill-lifecycle.md) for guidance on when to update vs create.

### Step 1: Identify the Learning

If `$ARGUMENTS` contains a context hint (e.g., "the cyclic data DoS fix"), use it to focus the extraction on that specific topic.

Analyze the conversation to identify:
- What problem was solved?
- What made the solution non-obvious?
- What would someone need to know to solve this faster next time?
- What are the exact trigger conditions (error messages, symptoms)?

Present a brief summary to the user:
```
I identified this potential skill:

**Problem:** [Brief description]
**Key insight:** [What made it non-obvious]
**Triggers:** [Error messages or symptoms]
```

### Step 2: Quality Assessment

Evaluate the candidate skill against these criteria:

| Criterion | Pass? | Evidence |
|-----------|-------|----------|
| **Reusable** - Helps future tasks, not just this instance | | [Why] |
| **Non-trivial** - Required discovery, not docs lookup | | [Why] |
| **Verified** - Solution actually worked | | [Evidence] |
| **Specific triggers** - Exact error messages or scenarios | | [What they are] |
| **Explains WHY** - Trade-offs and judgment, not just steps | | [How] |
| **Value-add** - Teaches judgment, not just facts Claude could look up | | [How] |

Use this assessment to decide whether the requested extraction has a durable result. An explicit request to extract/create/update a skill already authorizes that work; do not ask again merely to repeat the request. Ask only for a material missing decision or a newly proposed action outside that scope.

Honor the user’s decision and requested scope. If evidence is insufficient, report what is missing rather than writing an unverified lesson.

### Step 3: Gather Details

Use the requested name and destination. Otherwise choose a concise kebab-case name and the maintained collection/project scope established by the task. Ask only when an unresolved destination changes ownership or installation scope.

### Step 4: Optional Research

If a version-sensitive library/framework detail remains uncertain:
- Consult the relevant staged source first; use online primary documentation when available and needed
- Use the relevant versioned local mirror or official source for documentation
- Include relevant sources in the References section

Skip research for:
- Project-specific internal patterns
- Generic programming concepts
- Time-sensitive extractions

### Step 5: Generate the Skill

Use the template from [skill-template.md](references/skill-template.md).

**Quality standards:** Follow [quality-guide.md](references/quality-guide.md) to ensure the skill provides lasting value. Key points:
- Behavioral guidance over reference dumps
- Explain WHY, not just WHAT
- Specific triggers that compete well against other skills

### Step 6: Validate Before Saving

Run through the validation checklist in [skill-template.md](references/skill-template.md). If validation fails, fix the issues before saving.

### Step 7: Save the Skill

Create the directory and save:
- User-level: `~/.config/opencode/skills/[name]/SKILL.md`
- Project-level: `.agents/skills/[name]/SKILL.md`

Report success:
```
Skill saved to: [path]

The skill will be available in future sessions when the context matches:
"[first line of description]"
```

## Memory Consolidation

When extracting, consider how the new knowledge relates to existing skills:

**Combine or separate?**
- **Combine** if the new knowledge is a variation or edge case of an existing skill
- **Separate** if it has distinct trigger conditions or solves a fundamentally different problem
- When applicability overlaps, prefer updating the existing owner. Split only when triggers, constraints or reusable procedures are meaningfully distinct.

**Update vs create:**
- **Update** an existing skill when you've discovered additional edge cases, better solutions, or corrections
- **Create** a new skill when the knowledge has different trigger conditions, even if the domain is related

**Cross-referencing:**
- If skills are related but separate, add a "See also" section linking them
- Example: A skill for "debugging connection pool exhaustion" might link to "serverless cold start optimization"

## Skill Lifecycle

Skills aren't permanent. See [skill-lifecycle.md](references/skill-lifecycle.md) for guidance on:
- Updating skills with new discoveries
- Deprecating skills when tools or patterns change
- Archiving skills that are no longer relevant

## Rationalizations to Reject

If you catch yourself thinking any of these, do NOT extract:

- "This might be useful someday" - Only extract verified, reusable knowledge
- "Let me just save everything" - Quality over quantity
- "No one requested a new global workflow, but it seems valuable" - Preserve the authorized scope; an existing extraction request counts as authorization.
- "I'll skip the 'When NOT to Use' section" - It's mandatory for good skills
- "The description can be vague" - Specific triggers are essential for discovery

## Example Extraction

**Scenario:** User discovered that an AST visitor crashes with RecursionError when analyzing serialized files containing cyclic references (e.g., a list that contains itself).

**Identified learning:**
- Cyclic data structures create cyclic ASTs
- Visitor pattern without cycle tracking causes infinite recursion
- Need to track visited nodes or enforce depth limits

**Generated skill name:** `cyclic-ast-visitor-hardening`

**Key sections:**
- When to Use: "RecursionError in AST visitor", "analyzing untrusted serialized input"
- When NOT to Use: "Recursion from deeply nested (but acyclic) structures"
- Problem: Visitor doesn't track visited nodes, enters infinite loop on cycles
- Solution: Add `visited: set` parameter, check before recursing
- Verification: Cyclic test case completes without RecursionError
