https://github.com/rahulkumarsavita/Ai_Tester_Blueprint_4x_Course/blob/main/modules/week-03/sat/chapter-02/RICE_POT_TESTCASE/Test_Plan.md

https://github.com/rahulkumarsavita/Ai_Tester_Blueprint_4x_Course/blob/main/modules/week-03/sat/chapter-02/RICE_POT_TESTCASE/test_cases.md

What is Prompting and how to learn?

Better Mechanism to ask for the LLM

ASK --> Tell

if you ask LLM you will get only 20% of things with LLM

if you tell or instruct the LLM you will get 80%

You will never ask from the LLM. You will always tell the LLM

Telling of the LLM the right thing is called Prompting

How to we can leverage LLM

by using 3 ways we will get 100% with LLM

LLM - (100%)

1. Prompt Engineering(Skill, AI Agents)
2. RAG
3. Fine Tuning the LLM

Our target is for today learn about what is prompting how to use properly

defination

Prompting refers to the practice of providing specific instructions or input to an artificial intelligence(AI) model to obtain **desired responses**

In the context of AI and language models like GPT-4, prompting involves crafting queries or statements that guide the model to generate useful and relevant outputs

Prompt Engineering is the practice of designing and refining inputs(prompts) to effectively communicate with LLM to achieve desired outputs

Why prompting matters as QA

Without Good Prompts

================

Vague, inconsistent outputs

Hallucinaitons

Unusable testcase

Wasted time on corrections

With Good Prompts

==============

Precise,Structured outputs

Grounded responses

Production-ready test cases

Efficient first - pass results

=====================================

The Prompt Engineering Mindset

Prompt Engineering = COMMUNICATION SKILL

you are NOT "asking" the AI

you are INSTRUCTING it precisely

Think like:

	A manager giving clear requirements

	A teacher providing step-by-step guideance

        A QA lead definging acceptance criteria

==============================

This is fllow

PE - Skill - AI Agents

==============================

Core Principles of Prompt engineering

=================================

1. **Be Specific**
2. Bad: Write test cases for login
3. Good: "Write 5 functional testcases for email/password login, covering valid login, invalid email, invalid password, empty fields, and SQL Injection attempt.Use the Proper JIRA format: Test ID,Description, Steps, Expected Results"
4. **Provide Context:**
5. Bad: Test the API
6. Good: Given this API endpoint documentation:[paste docs], write testcases covering happy, error scenarios, and edge cases"
7. **Define Output Formate**
8. Bad: Generate Bug Report
9. Good: Generate a bug report using JIRA format: Title, Environment, Steps to Reproduce,Expected Result, Actual Result,Severity, Attachements
10. **Set Constraints:**
11. Bad: "Help me test"
12. Good:"Using ONLY the PRD provided,generate testcases.Do NOT assume any feature not mentioned.If information is missing, state 'Not specified in PRD'"

**Steps to Follow for Effective Prompt Engineering**

1. Define the Goal
2. Gather Context
3. Choose Prompting Strategy
4. Structure the Prompt
5. Add Constraints
6. Test and Iterate
7. Document and Reuse
