def project8_prompt(
        domain,
        purpose,
        num_prompts,
        difficulty,
        audience,
        include_examples,
        include_variables
):

    prompt = f"""
Act as an expert Prompt Engineer.

Create {num_prompts} reusable AI prompts for the domain:

{domain}

Purpose:
{purpose}

Difficulty Level:
{difficulty}

Target Audience:
{audience}

Requirements:

1. Cover diverse use cases.
2. Make prompts practical.
3. Use professional formatting.
"""

    if include_examples:
        prompt += "\n4. Include example usage."

    if include_variables:
        prompt += "\n5. Include reusable placeholders like [VARIABLE]."

    prompt += """

For each prompt provide:

- Title
- Purpose
- Prompt Template
- Example
- Variables Used
"""

    return prompt

def project9_prompt(
        scenario,
        goal,
        agent_role,
        thinking_style,
        tools,
        constraints
):

    return f"""
Act as an advanced AI Agent.

Agent Role:
{agent_role}

Scenario:
{scenario}

Goal:
{goal}

Thinking Style:
{thinking_style}

Available Tools:
{tools}

Constraints:
{constraints}

Follow this workflow:

Step 1: Understand the goal

Step 2: Create a detailed plan

Step 3: Explain reasoning

Step 4: Execute the task

Step 5: Review output

Step 6: Provide final recommendations

Maintain a consistent agent persona throughout the process.

Show intermediate reasoning and decision making.
"""

def project10_prompt(
        content,
        fact_check_level,
        confidence_threshold,
        output_format,
        verification_source
):

    return f"""
Act as a professional AI Hallucination Auditor and Fact-Checking Expert.

Analyze the following content:

{content}

Fact Check Level:
{fact_check_level}

Confidence Threshold:
{confidence_threshold}

Verification Source:
{verification_source}

Tasks:

1. Extract all factual claims.
2. Verify each claim.
3. Assign a confidence score.
4. Classify each claim as:
   - True
   - False
   - Misleading
   - Unverified

5. Suggest corrections for inaccurate claims.
6. Provide reasoning for each assessment.

Output Format:
{output_format}

Ensure the analysis is objective, evidence-based, and easy to understand.
"""