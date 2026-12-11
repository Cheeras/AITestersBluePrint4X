# AI Testers Blueprint 4X

AI Testers Blueprint 4X is a hands-on learning repository for software testers who want to use generative AI in testing workflows. It combines foundational notes, reusable prompt-engineering templates, and practical test-automation examples.

## Learning Roadmap

The complete learning path is available in the [AI Tester Blueprint roadmap](RoadMap/AITesterBluePrintRoadMap.png).

## Repository Contents

### Chapter 0: 30-Day Challenge — Mastering AI Testing for QA Engineers

A 9-day foundational series covering the essentials of AI-assisted testing.

| Day | Topic |
|---|---|
| [Day 1](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day1.md) | Introduction to AI in Testing |
| [Day 2](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day2.md) | Prompt Engineering Basics |
| [Day 3](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day3.md) | Test Case Generation with AI |
| [Day 4](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day4.md) | Bug Analysis & Reporting |
| [Day 5](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day5.md) | AI for Test Automation |
| [Day 6](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day6.md) | AI Agents in Testing |
| [Day 7](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day7.md) | RAG & Advanced Topics |
| [Day 8](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day8.md) | Connecting AI to the Real QA Ecosystem |
| [Day 9](chapter_00_30DayChallengeMastering_AITesting_For_QA_Engineers/Day9.md) | LangFlow & LangChain — Visual AI Agent Builders |

### Chapter 1: LLM Basics

- [Anti-hallucination rules](chapter_01_LLMBasics/ANTI-HALLUCINATION.rules.md) for producing more reliable, evidence-based AI responses.

### Chapter 2: Prompt Engineering

- [Salesforce login automation task](chapter_02_prompt_eng/00_Task1.md)
- [RICE-POT prompt template](chapter_02_prompt_eng/01_RICE_POT_Template.md)
- [RICE-POT example](chapter_02_prompt_eng/02_RICE_POT.example.md)
- [Enterprise Selenium framework plan](chapter_02_prompt_eng/04_Plan_Framework.md)
- [Salesforce Selenium automation framework](chapter_02_prompt_eng/RICE_POT_SeleniumAdvancedFramework/)
- [Enterprise VWO Login Test Plan](chapter_02_prompt_eng/prompt_templates/app_vwo_testplan.md) — Comprehensive enterprise-grade test plan for the VWO login dashboard, aligned with PRD requirements
- [Test Cases — Login & Registration](chapter_02_prompt_eng/Task1_9thAug_TestCasesCreation_UsingLocalLLMOllama/testcase.md) — Markdown-formatted test cases for login and registration flows
- [Command Code — Install & Login Notes](chapter_02_Prompt_Eng/CommandCodeNotes.md) — How to install and log in to the Command Code CLI from the terminal on Windows and macOS

#### Prompt Templates

Ready-to-use prompt templates for various QA workflows:

| Template | Description |
|---|---|
| [API Test Case Generator](chapter_02_prompt_eng/prompt_templates/apitestcasegenerator.md) | Generate API test cases from endpoint specs |
| [Bug Analysis](chapter_02_prompt_eng/prompt_templates/bugananlysis.md) | Analyze and triage bug reports |
| [Bug Classification](chapter_02_prompt_eng/prompt_templates/bugclassification.md) | Classify bugs by severity, priority, and component |
| [Bug Report from Issue](chapter_02_prompt_eng/prompt_templates/bugreportfromissue.md) | Convert raw issues into structured bug reports |
| [Convert Notes to Bug Report](chapter_02_prompt_eng/prompt_templates/convertnotestoBugReport.md) | Transform informal notes into formal bug reports |
| [Negative Test Case Generator](chapter_02_prompt_eng/prompt_templates/negativetestcase.md) | Generate negative/edge-case test scenarios |
| [PRD to Test Case](chapter_02_prompt_eng/prompt_templates/prdtotestcase.md) | Convert product requirements into test cases |
| [Regression Test Case](chapter_02_prompt_eng/prompt_templates/regressiontestcase.md) | Generate regression test suites |
| [Test Case Creator](chapter_02_prompt_eng/prompt_templates/testcase_creator.md) | General-purpose test case generation |

## RICE-POT Prompting Framework

RICE-POT is a reusable structure for writing clear and complete prompts.

| Element | Meaning | Guiding question |
| --- | --- | --- |
| **R** | Role | Who should the AI act as? |
| **I** | Instructions | What should the AI do? |
| **C** | Context | What background information does it need? |
| **E** | Examples | What does a good result look like? |
| **P** | Parameters | What rules or constraints apply? |
| **O** | Output | How should the response be structured? |
| **T** | Tone | How should the response sound? |

Use only the elements that add useful clarity. A compact prompt can follow this structure:

```text
Role: Act as a [role or subject-matter expert].
Instructions: [Describe the task with clear action verbs.]
Context: [Provide the objective, audience, and relevant background.]
Examples: [Show one or more examples of the desired result.]
Parameters: [List inclusions, exclusions, limits, and constraints.]
Output: Return the answer as [table, checklist, JSON, report, code, etc.].
Tone: Use a [professional, friendly, technical, concise, etc.] tone.
```

## Salesforce Selenium Framework

The Chapter 2 example applies the RICE-POT plan to an enterprise-style Salesforce login test suite built with:

- Java 11 and Maven
- Selenium WebDriver and WebDriverManager
- TestNG with data-driven valid and invalid login scenarios
- Page Object Model with PageFactory
- Chrome, Firefox, and Edge execution
- Extent Reports, Log4j2 logging, and failure screenshots
- Thread-local WebDriver management for parallel execution

### Project Structure

```text
RICE_POT_SeleniumAdvancedFramework/
|-- pom.xml
|-- testng.xml
`-- src/test/
    |-- java/com/salesforce/qa/
    |   |-- base/
    |   |-- listeners/
    |   |-- pages/
    |   |-- testdata/
    |   |-- tests/
    |   `-- utils/
    `-- resources/
        |-- config.properties
        `-- log4j2.xml
```

### Prerequisites

- JDK 11 or later
- Apache Maven 3.8 or later
- Chrome, Firefox, or Edge installed for the selected test suite
- Valid Salesforce test credentials for the positive login scenario

### Configure and Run

1. Open `src/test/resources/config.properties` inside the framework directory.
2. Replace `${username}` and `${password}` with credentials for a dedicated Salesforce test account. Never commit real credentials.
3. From the framework directory, run:

```bash
mvn clean test
```

The default `testng.xml` suite runs valid and invalid login tests in Chrome, Firefox, and Edge. Generated logs, Maven build output, and HTML test reports are excluded from version control.

## Chapter 3: Local TestCase Generator

A Python-based Streamlit web application that generates structured test cases from JIRA issues or manual requirements using local (Ollama) or cloud (Groq) LLMs.

### Features

- **JIRA Integration** — Fetch requirements directly from JIRA issues using the REST API
- **Manual Input** — Paste requirements directly for quick test case generation
- **Dual LLM Support** — Choose between local Ollama (`gemma3:1b`) or cloud Groq (`llama-3.1-8b-instant`)
- **Connection Testing** — Built-in buttons to verify JIRA, Ollama, and Groq connectivity
- **Anti-Hallucination Rules** — Automatically appends verification rules from Chapter 1 to every prompt
- **Markdown Output** — Generates formatted test case tables with download capability

### Project Structure

```text
chapter_03_Local_TC_Generator/
└── Task1_10Aug_Local_TestCaseGenerator/
    ├── app.py                    # Streamlit entry point
    ├── requirements.txt          # Python dependencies
    ├── .env.example              # Environment variable template
    ├── src/
    │   ├── jira_client.py        # JIRA REST API wrapper
    │   ├── llm_service.py        # Ollama + Groq abstraction layer
    │   ├── prompt_builder.py     # Prompt construction from template + rules
    │   ├── output_handler.py     # Format, validate, and save test cases
    │   └── resources/
    │       ├── plan.md           # Architecture plan
    │       └── RoughDiagramofLocalTestcaseGenerator.png
    ├── templates/
    │   └── testcase_creator.md   # QA prompt template
    └── output/                   # Generated test case files
```

### Prerequisites

- Python 3.11+
- Ollama (optional, for local LLM) — install from [ollama.com](https://ollama.com)
- Groq API key (optional, for cloud LLM) — free at [console.groq.com](https://console.groq.com/keys)

### Configure and Run

1. Copy `.env.example` to `src/.env` and fill in your credentials.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

4. Open **http://localhost:8501** in your browser.

### Architecture

The application follows a modular service-layer pattern:

- **Streamlit UI** (`app.py`) — 4 tabs: Settings, JIRA Fetch, Manual Input, Generated Output
- **JIRA Client** (`jira_client.py`) — Connects to Atlassian Cloud via `atlassian-python-api`
- **LLM Service** (`llm_service.py`) — Abstract provider pattern with Ollama (local) and Groq (cloud) implementations
- **Prompt Builder** (`prompt_builder.py`) — Merges the QA template with requirements and anti-hallucination rules
- **Output Handler** (`output_handler.py`) — Cleans LLM responses, validates table format, saves to file

## Chapter 4: JobKit AI (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will explore AI-assisted job application tools and workflows for QA professionals.

## Chapter 5: JobTracker AI (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will cover AI-powered job tracking and application management.

## Chapter 6: Branding & LinkedIn Skills (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will focus on AI-driven personal branding and LinkedIn profile optimization for QA engineers.

## Chapter 7: AI Agent Basics — Jira Test Plan Creator

Chapter 7 includes a local BLAST/A.N.T. agent that accepts one Jira Cloud issue key, retrieves the issue context through read-only APIs, and generates an English, document-level Markdown QA test plan with OpenRouter and `deepseek/deepseek-v4-flash`.

- [Jira Test Plan Creator project](chapter_07_AIAgentBasics/Test-Plan-Agent-BLAST-Framework/)
- [Setup and usage guide](chapter_07_AIAgentBasics/Test-Plan-Agent-BLAST-Framework/README.md)
- [BLAST project constitution](chapter_07_AIAgentBasics/Test-Plan-Agent-BLAST-Framework/LLM.md)
- [Architecture SOP](chapter_07_AIAgentBasics/Test-Plan-Agent-BLAST-Framework/architecture/SOP.md)

### Features

- Read-only Jira Cloud issue, field-metadata, and comment retrieval
- Local Create Plan and Settings interfaces
- Independent Jira and OpenRouter connection tests
- Provider-neutral LLM boundary with DeepSeek through OpenRouter
- Strict structured-output and deterministic validation
- English-only output with one bounded language-repair attempt
- Explicit assumptions and clarification questions for missing Jira information
- Local Markdown preview, download, and ignored `.tmp/output/` persistence
- No generated test scenarios, test cases, test steps, or expected-result tables

### Test Plan Output

The generated plan contains Objective, Scope, Inclusion, Test Environment, Defect Reporting Procedure, Test Strategy, Test Schedule, Test Deliverables, Entry and Exit Criteria, Test Execution, Test Closure, Tools, Risks and Mitigations, and Approvals.

### Run Locally

The application requires Python 3.11 or newer and has no third-party Python dependencies.

```powershell
cd chapter_07_AIAgentBasics\Test-Plan-Agent-BLAST-Framework
python app.py
```

## Chapter 8: n8n — AI Agent Workflows

[n8n](https://n8n.io) is an open-source workflow automation platform. This chapter contains exported n8n AI agent workflows for JIRA operations and bug triage automation.

### Prompt Resources

| File | Description |
|---|---|
| [Raw Bug Triage Prompt](chapter_08_n8n/01_RAW_BugTriageprompt.md) | Original bug triage prompt |
| [Modified Bug Triage Prompt v1](chapter_08_n8n/02_Modified_BugTraigePromp.prompt.md) | First iteration of the triage prompt |
| [Modified Bug Triage Prompt v2](chapter_08_n8n/03_Modified_BugTriagePrompt.prompt.md) | Refined bug triage prompt |

### n8n AI Agent Workflows (JSON)

| Workflow | Description |
|---|---|
| [Fetch JIRA Ticket](chapter_08_n8n/Agents/01_FetchJIRATicket_AIAgent.json) | Agent that retrieves JIRA ticket details |
| [Create JIRA Ticket](chapter_08_n8n/Agents/02_CreateJIRATicket_AIAgent.json) | Agent that creates new JIRA tickets |
| [Update JIRA Ticket](chapter_08_n8n/Agents/03_UpdateExistingJIRATicket_AIAgent.json) | Agent that updates existing JIRA tickets |
| [Fetch JIRA + Local LLM (Ollama)](chapter_08_n8n/Agents/04_FetchJIRA_Ticket_TC_Agent_Local_LLM_Ollama.json) | Agent that fetches JIRA tickets and processes them with a local Ollama LLM |
| [Bug Triage Agent](chapter_08_n8n/Agents/05_BugTriageAIAgent.json) | Agent that triages bugs using AI classification |
| [Screenshot to Bug Reporter (DeepSeek)](chapter_08_n8n/Agents/08_Screenshot_To_Bug_Reporter_AIAgent_Deepseek.json) | Webhook-driven workflow that analyzes a UI screenshot via DeepSeek Vision and creates a GitHub issue |
| [Screenshot to Bug Reporter (Groq + Jira)](chapter_08_n8n/Agents/09_Screenshot_to_Bug_Reporter_AIAgent_UI.json) | Form-driven workflow that analyzes an uploaded UI screenshot, creates a structured Jira Bug, and attaches the original screenshot |
| [Screenshot to Bug Reporter (Webhook)](chapter_08_n8n/Agents/10_Screenshot_to_Bug_Rep_AIAgent_WebHook.json) | Webhook-triggered version that accepts multipart file upload or JSON `imageUrl` payload |

### Reference Notes

| File | Description |
|---|---|
| [Webhook Understanding Guide](chapter_08_n8n/WebhookUnderstanding.md) | Comprehensive beginner-friendly guide on webhooks with layman and real-time examples |
| [Short Notes](chapter_08_n8n/short_notes.md) | Quick reference on n8n workflow creation approaches |

### How to Use

1. Import the JSON files into your n8n instance (n8n.io or self-hosted).
2. Configure the JIRA credentials and LLM nodes as needed.
3. Activate the workflows and trigger them via webhooks or schedules.

The Screenshot to Bug Reporter workflow setup and acceptance checks are documented in [its plan](chapter_08_n8n/Agents/plan_codex.md). Configure the referenced Groq Header Auth and Jira Cloud credentials after import; no secrets are stored in the export.

## Screenshot to Bug Reporter — Web UI

A lightweight, Vercel-deployed web UI for the **Screenshot to Bug Reporter** agent. Testers upload a UI screenshot (plus optional error logs and a Jira project key) and the n8n workflow drafts a complete Jira bug with the screenshot attached.

- **Live URL:** [https://bug-reporter-tawny.vercel.app](https://bug-reporter-tawny.vercel.app)
- [UI source code](ui_scerenshottobugAIAgent/) — single `index.html` with vanilla HTML/CSS/JS (no frameworks, no build step)
- **Flow:** Static UI → POST multipart form → n8n Webhook → Groq Vision → Jira Create Bug → Attach Screenshot
- **Webhook endpoint:** `https://aitestersqa.app.n8n.cloud/webhook/screenshot-to-bug-webhook`

## Chapter 9: LangFlow — AI Agent Workflows

[LangFlow](https://github.com/langflow/langflow) is an open-source visual framework for building AI agent workflows. It is installed locally and runs at `http://127.0.0.1:7860`.

### Installation Guide

A complete step-by-step installation guide is available at:
- [LangFlow Installation Guide](chapter_09_LangFlow/Notes/LangFlowInstallationGuide.md)

### Setup

```powershell
# 1. Install LangFlow
pip install langflow

# 2. Install the Groq and Composio/Jira provider bundles
pip install "lfx-bundles[groq,composio]"

# 3. Start LangFlow
python -m langflow run --host 127.0.0.1 --port 7860
```

Open **http://localhost:7860** in your browser.

### Current Contents

| File | Description |
|---|---|
| [LangFlow AI Agents](chapter_09_LangFlow/AIAgents/) | Directory for LangFlow workflow exports |
| [LangFlow Tasks](chapter_09_LangFlow/Task_Agents/) | Directory for task-specific agent workflows |
| [Installation Guide](chapter_09_LangFlow/Notes/LangFlowInstallationGuide.md) | Complete step-by-step local setup guide |
| [Quick Install Guide](chapter_09_LangFlow/Notes/LangFlowInstall.md) | Quick pip-based installation steps |
| [Short Notes](chapter_09_LangFlow/Notes/shortnote.md) | Quick reference on LangFlow concepts and comparison with other tools |

### LangFlow AI Agent Workflows

| Workflow | Description |
|---|---|
| [Hello World (Groq)](chapter_09_LangFlow/AIAgents/01__GROQ_LangFlow_Simple_HelloWorld.json) | Simple Groq-based chat flow — Chat Input → Groq → Chat Output |
| [Bug Triaging Agent v2](chapter_09_LangFlow/AIAgents/AI4X_002_Bug_Triaging_Agent.json) | Bug triaging agent using API Request → Parser → Prompt → DeepSeek |
| [Bug Triaging Agent v3](chapter_09_LangFlow/AIAgents/AI4X_003_Bug_Triage_AI_Agent.json) | Refined bug triaging agent with Jira API integration and structured output |
| [Jira Composio Connector](chapter_09_LangFlow/AIAgents/JIRAComposia.json) | Jira integration via Composio bundle — fetch issue details using Composio API Key |
| [Bug Triaging Agent (Composio)](chapter_09_LangFlow/AIAgents/005_Bug_Triaging_AIAgent_Composio.json) | Retrieves a Jira issue with Composio, parses its details, and uses DeepSeek to generate a bug-triage response |
| [Agent Notes](chapter_09_LangFlow/AIAgents/notes.md) | Quick notes on system messages and agent behavior |

### Key Features

- **Visual drag-and-drop builder** — No Python required to build AI agent workflows
- **Multiple LLM providers** — Groq, OpenAI, Anthropic, Ollama, Google, DeepSeek, and more via Bundles
- **Pre-built components** — Chat Input/Output, Prompt Templates, RAG, Agents, MCP Tools
- **Playground** — Test your flows directly in the browser
- **Export as JSON** — Save and share flows for reusability

### First Flow: Chat with Groq

1. Open **http://localhost:7860**
2. Create a new flow
3. From **Bundles** tab, add **Groq** to canvas
4. From **Components → Input & Output**, add **Chat Input** and **Chat Output**
5. Connect: Chat Input → Groq → Chat Output
6. Configure Groq with your API key and select a model
7. Click **Playground** and start chatting

## Chapter 10: RAG Basics (Retrieval-Augmented Generation)

Foundational notes on Retrieval-Augmented Generation — the technique that grounds LLM responses in external knowledge to reduce hallucination and enable private-data queries.

| File | Description |
|---|---|
| [RAG Notes](chapter_10_RAG_Basics/RAGNotes.md) | Core RAG concepts and architecture overview |
| [RAG Understanding (Raw)](chapter_10_RAG_Basics/RAGUnderstandingRaw.md) | Raw notes covering the problem RAG solves — knowledge cut-off, hallucination, and private-data access |
| [RAG Understanding Diagram](chapter_10_RAG_Basics/RAGUnderstaning.png) | Visual diagram of the RAG workflow |

### What RAG Solves

Large Language Models (GPT, Claude, Gemini, Llama, DeepSeek, etc.) have three critical limitations that RAG addresses:

- **Knowledge Cut-Off** — LLMs only know data up to their training date
- **Hallucination** — LLMs may confidently generate plausible but incorrect information
- **No Access to Private Data** — LLMs cannot reach internal documents, databases, JIRA tickets, or proprietary knowledge bases

RAG bridges these gaps by retrieving relevant documents from a knowledge base and injecting them into the LLM prompt at inference time.

## Chapter 11: RAG Implementation (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will implement a complete RAG pipeline — chunking documents, generating embeddings, storing them in a vector database, and retrieving relevant context for LLM queries.

## Chapter 12: RAG QA Buddy AI (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will explore building a RAG-powered QA assistant that answers testing questions using a curated knowledge base of notes, prompts, and project documentation.

## Chapter 13: MCP Basics (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will cover the Model Context Protocol (MCP) — an open standard for connecting LLMs to external tools, data sources, and services.

## Chapter 14: MCP — Create VIDE (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will walk through creating a custom MCP server (VIDE) and integrating it with AI agents for testing workflows.

## Chapter 15: Python and PyTest

Beginner-friendly Python examples introduce programming fundamentals that are useful when learning test automation with PyTest.

### Python Basics

| Example | Topic |
|---|---|
| [Hello World](chapter_15_Python_PyTest/ex_01_Python_Basics/001_Helloworld.py) | Running a first Python statement |
| [Comments](chapter_15_Python_PyTest/ex_01_Python_Basics/002_Comments.py) | Single-line and multi-line comments |
| [Print Command](chapter_15_Python_PyTest/ex_01_Python_Basics/04_PrintCommand.py) | Printing values and using `sep` and `end` |

### Keywords, Variables, and Identifiers

| Example | Topic |
|---|---|
| [Keywords](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/004_Keywords.py) | Python reserved words |
| [Variables](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/005_Variables.py) | Assigning values to variables |
| [Identifiers](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/006_Identifier.py) | Naming variables |
| [Variable types and complex numbers](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/007_Variable_P2.py) | Built-in types and complex-number attributes |
| [Dynamic typing](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/008_Dynamic_Type.py) | Reassigning variables to values of different types |
| [Identifier rules](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/00_RULE.md) | Complete reference for Python identifier rules |
| [Long identifiers](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/009_Ind.py) | Using descriptive long variable names |
| [Basic math](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/010_IQ_Math.py) | Arithmetic operations |
| [Operator precedence](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/011_IQ.py) | BODMAS rule in Python |
| [Multiple variables](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/012_Multi_Var.py) | Assigning multiple variables in one line |
| [String + number](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/013_MathIQ.py) | Concatenating strings with numbers |
| [Built-in functions](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/014_Math.py) | Using `max()` and `min()` |
| [Type conversion](chapter_15_Python_PyTest/ex_02_Keywords_Identifier/015_IQ.py) | Converting int to str with `str()` |

### Literals

| Example | Topic |
|---|---|
| [Literals](chapter_15_Python_PyTest/ex_03_literals/16_Literal.py) | Assigning values of different types |
| [Multi-line comments](chapter_15_Python_PyTest/ex_03_literals/17_Multi_Line_comment.py) | Single-line and multi-line comments |
| [Multi-line comments (alt)](chapter_15_Python_PyTest/ex_03_literals/18_MC.py) | Alternative multi-line comment syntax |

### Literals, Data Types, and User Input

| Example | Topic |
|---|---|
| [Built-in functions](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/19.py) | Using `type()`, `max()`, and `min()` |
| [Built-in functions (pow, abs)](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/20_BuiltIn.py) | Using `pow()` and `abs()` |
| [User input](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/21_UI.py) | Reading input with `input()` |
| [User input with int conversion](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/22_UI_IQ.py) | Converting input to integer and adding |
| [String basics](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/23_String.py) | String type, length, and methods (`upper()`, `lower()`) |
| [String type conversion](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/24_String_Concat.py) | Converting string to int with `int()` |
| [String concatenation](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/25_IQ.py) | Joining strings with `+` |
| [Literal types](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/26_Literals.py) | Decimal, binary, octal, hex, float, string, bool, complex |
| [Escape sequences](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/27_Literal_Escape.py) | `\n`, `\t`, `\b` escape characters |
| [String basics (alt)](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/28_String.py) | Single vs double quotes and `type()` |
| [Task — 3-number calculator](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/29_Task1.py) | Sum, subtraction, multiplication, division of 3 user inputs |
| [Task — quotient & remainder](chapter_15_Python_PyTest/ex_04_Literal_DT_UI_BF/30_Task2.py) | Compute quotient (`/`) and remainder (`%`) from user input |

### Operators

| Example | Topic |
|---|---|
| [Arithmetic operators](chapter_15_Python_PyTest/ex_05_Operators/31_Arth_Op.py) | `+`, `-`, `*`, `/`, `//`, `%`, `**` with unary signs |
| [Comparison operators](chapter_15_Python_PyTest/ex_05_Operators/32_Comp_Op.py) | `==`, `!=`, `>`, `<` comparisons |
| [Equality operator](chapter_15_Python_PyTest/ex_05_Operators/33_Logic_Op.py) | Comparing values with `==` |
| [Logical operators](chapter_15_Python_PyTest/ex_05_Operators/38.py) | `not`, `and`, comparing variables with comparison operators |
| [Logical or/and](chapter_15_Python_PyTest/ex_05_Operators/39.py) | Boolean logic with `or` and `and` |
| [Not-equal check](chapter_15_Python_PyTest/ex_05_Operators/40.py) | Using `!=` to compare values |
| [Ternary operator](chapter_15_Python_PyTest/ex_05_Operators/42_Ternary_Op.py) | One-line if-else conditional expression |
| [Membership operators](chapter_15_Python_PyTest/ex_05_Operators/43_Membership.py) | `in` / `not in` plus `math` module functions |

### Conditions

| Example | Topic |
|---|---|
| [If-else voting check](chapter_15_Python_PyTest/ex_06_Conditions/44_IfElse.py) | Age-based access control with `if`/`else` |
| [Nested if — even/odd](chapter_15_Python_PyTest/ex_06_Conditions/45_IfElseIfElse.py) | Nested conditions to check even/odd numbers |
| [Find max of 3 numbers](chapter_15_Python_PyTest/ex_06_Conditions/46_FindMax3Numbers.py) | `if`/`elif`/`else` to find the largest input |

### Match (Pattern Matching)

| Example | Topic |
|---|---|
| [Match statement](chapter_15_Python_PyTest/ex_07_Match/47_match.py) | Python 3.10+ `match` — switch-case equivalent with days-of-week |
| [Match with HTTP status](chapter_15_Python_PyTest/ex_07_Match/48.py) | Matching multiple values (`200 \| 201`) and `_` default |
| [Match with tuples](chapter_15_Python_PyTest/ex_07_Match/49_multiple.py) | Destructuring tuples: origin, X-axis, Y-axis, point |

### For Loops

| Example | Topic |
|---|---|
| [For loop basics](chapter_15_Python_PyTest/ex_08_Loops/50_Loop.py) | `range(start, stop, step)` with a custom step |
| [For loop variants](chapter_15_Python_PyTest/ex_08_Loops/51_For_Variants.py) | Iterating with `range(3, 5)` |
| [For loop with step](chapter_15_Python_PyTest/ex_08_Loops/52_Loop2.py) | `range(0, 10, 1)` — 0 through 9 |
| [For loop default range](chapter_15_Python_PyTest/ex_08_Loops/53_For_Negative.py) | `range(10)` — single-argument form, 0 through 9 |
| [For loop test IDs](chapter_15_Python_PyTest/ex_08_Loops/54_Test.py) | Simulating QA test execution with `range(1, 6)` |
| [For with if inside](chapter_15_Python_PyTest/ex_09_While_Loop/57_IQ.py) | `if` inside a loop — printing "Five" at `i == 5` |
| [break statement](chapter_15_Python_PyTest/ex_09_While_Loop/58_IQ1.py) | Stop the loop early with `break` |
| [continue statement](chapter_15_Python_PyTest/ex_09_While_Loop/59_IQ1.py) | Skip an iteration with `continue` |
| [Nested for loops](chapter_15_Python_PyTest/ex_09_While_Loop/60_Loop.py) | Loop inside a loop — printing `(i, j)` pairs |
| [Loop with break/else](chapter_15_Python_PyTest/ex_09_While_Loop/61_Misc.py) | `break` and `else` behavior in loops |
| [pass statement](chapter_15_Python_PyTest/ex_09_While_Loop/62_Pass.py) | `pass` — do-nothing placeholder in a loop |
| [Even numbers](chapter_15_Python_PyTest/ex_09_While_Loop/63_Even.py) | Printing even numbers using `%` |
| [Odd numbers](chapter_15_Python_PyTest/ex_09_While_Loop/64_Odd.py) | Printing odd numbers with `continue` |

### While Loops

| Example | Topic |
|---|---|
| [While loop](chapter_15_Python_PyTest/ex_09_While_Loop/55_While.py) | `while` with a counter and `+=` increment |
| [While loop test IDs](chapter_15_Python_PyTest/ex_09_While_Loop/56_While1.py) | Running test cases with a `while` counter |

### Functions

| Example | Topic |
|---|---|
| [Define and call](chapter_15_Python_PyTest/ex_10_Functions/64_Fn.py) | Creating a function with `def` and calling it |
| [Function introduction](chapter_15_Python_PyTest/ex_10_Functions/65_Fn.py) | Reusable code, built-in functions, user-defined functions, and user input |
| [No parameters and no return](chapter_15_Python_PyTest/ex_10_Functions/66_Mul.fn.py) | Defining and calling a `greet()` function that only prints output |
| [Parameters and arguments](chapter_15_Python_PyTest/ex_10_Functions/67_Arg_Para.Fn.py) | Passing string and numeric values to a function parameter |
| [No return type example](chapter_15_Python_PyTest/ex_10_Functions/68_Type1.py) | Function classification with no return value and no arguments |
| [Returning a value](chapter_15_Python_PyTest/ex_10_Functions/69_Type2.py) | Returning text from a function and storing it in a variable |
| [Argument without return](chapter_15_Python_PyTest/ex_10_Functions/70_Type3.py) | Adding two arguments without returning the result |
| [Argument with return](chapter_15_Python_PyTest/ex_10_Functions/71_Type4.py) | Returning the sum of three arguments |
| [Default parameter](chapter_15_Python_PyTest/ex_10_Functions/72_Default.Fn.py) | Using a default value when an argument is omitted |
| [Multiple return values](chapter_15_Python_PyTest/ex_10_Functions/73_Fn_Mul_Return.py) | Returning and unpacking sum, difference, and multiplication results |
| [Keyword arguments](chapter_15_Python_PyTest/ex_10_Functions/74_Fn_Keyword_arg.py) | Passing arguments by parameter name regardless of argument order |
| [Input through a function](chapter_15_Python_PyTest/ex_10_Functions/75_UI.Fn.py) | Passing user-entered text to a function |
| [Function combinations](chapter_15_Python_PyTest/ex_10_Functions/76_AllFn.py) | Built-in functions, default arguments, multiple parameters, and return values |
| [Default function values](chapter_15_Python_PyTest/ex_10_Functions/77_IQ.py) | Calling a function with no arguments, positional arguments, and keyword arguments |
| [Variable-length arguments](chapter_15_Python_PyTest/ex_10_Functions/78_Infinite_Arg.py) | Accepting and iterating over multiple arguments with `*args` |
| [Pizza toppings with `*args`](chapter_15_Python_PyTest/ex_10_Functions/79_Ex.py) | Creating a reusable function that accepts variable pizza toppings |

### Global and Nested Functions

| Example | Topic |
|---|---|
| [Local and global scope](chapter_15_Python_PyTest/ex_11_Functions_Global/80_Fn.py) | Accessing a global variable and a function-local variable |
| [Public and private scope](chapter_15_Python_PyTest/ex_11_Functions_Global/81_ScopeFn.py) | Function and module scope, demonstrated with public and private terminology |
| [Nested functions](chapter_15_Python_PyTest/ex_11_Functions_Global/82_Nested_Fn.py) | Defining inner functions, variable shadowing, and closure-style scope |

### Decorators

| Example | Topic |
|---|---|
| [Basic decorator](chapter_15_Python_PyTest/ex_12_Decorator_TypeConversion/83_Deco.py) | Defining a decorator function and applying it with `@` syntax |
| [Decorator implementation](chapter_15_Python_PyTest/ex_12_Decorator_TypeConversion/84_Deco_Impl.py) | Full decorator pattern — wrapper function, `@` syntax, and before/after execution flow |
| [Decorator fix](chapter_15_Python_PyTest/ex_12_Decorator_TypeConversion/85_Dec_New.py) | Fixed decorator — `return wrapper` at correct indentation level |
| [Without decorator](chapter_15_Python_PyTest/ex_12_Decorator_TypeConversion/86_No_Decp.py) | Manual before/after function calls without decorator syntax |
| [Timing decorator](chapter_15_Python_PyTest/ex_12_Decorator_TypeConversion/87_Time_log.py) | Decorator that measures and logs function execution time using `time.time()` |
| [Multiple decorators](chapter_15_Python_PyTest/ex_12_Decorator_TypeConversion/88_Multip_Decor.py) | Stacking multiple `@decorator1` / `@decorator2` on one function |
| [Type conversion](chapter_15_Python_PyTest/ex_12_Decorator_TypeConversion/89_TypeConversion.py) | Using `int()`, `str()`, `float()`, `bool()`, `list()`, `tuple()`, `set()`, `dict()` |

### Lambda Expressions

| File | Description |
|---|---|
| [Lambda Guide](chapter_15_Python_PyTest/ex_13_Lambda_Exp/LambdaGuide.md) | Complete beginner-to-advanced guide — syntax, vs normal functions, map/filter/sorted, ternary, best practices, and common pitfalls |
| [Lambda Automation Use Cases](chapter_15_Python_PyTest/ex_13_Lambda_Exp/Lambda_Automation_UseCases.md) | Real-world lambda patterns in Playwright, Selenium, and API testing — sorting, filtering, transforming test data, dynamic assertions, and best practices |
| [Lambda ELI5 Guide](chapter_15_Python_PyTest/Lambda_ELI5_Guide.html) | Standalone dark-mode HTML page — visual, story-driven introduction to lambdas |
| [Lambda basics](chapter_15_Python_PyTest/ex_13_Lambda_Exp/90_Lambda.py) | Basic lambda — triple and double number examples |
| [Lambda with multiple args](chapter_15_Python_PyTest/ex_13_Lambda_Exp/91_Ex.py) | Lambda with 2 and 3 arguments — multiply and sum |
| [Lambda with user input](chapter_15_Python_PyTest/ex_13_Lambda_Exp/92_UI_Lambda.py) | Lambda with `input()` — check even/odd using ternary |

### List and Tuple

| Example | Topic |
|---|---|
| [List vs Tuple Guide](chapter_15_Python_PyTest/ex_14_List_Tuple/ListvsTuple.md) | Detailed comparison — mutability, performance, layman analogy, and real-world use cases |
| [List basics](chapter_15_Python_PyTest/ex_14_List_Tuple/93_List.py) | Creating lists, indexing, `type()`, `len()` |
| [List modification](chapter_15_Python_PyTest/ex_14_List_Tuple/94_List_IQ.py) | Modifying list elements by index, iterating with `for` and `range()` |
| [List append](chapter_15_Python_PyTest/ex_14_List_Tuple/95_LIst_All_Fn.py) | Indexing and `append()` to grow a list |
| [List pop & clear](chapter_15_Python_PyTest/ex_14_List_Tuple/96_List_Ex.py) | `pop()` — remove by index, `clear()` — empty the list |
| [List methods & nested](chapter_15_Python_PyTest/ex_14_List_Tuple/97_IQ.py) | `index()`, `count()`, nested lists (matrix), `max()`/`min()`/`sum()` |
| [Tuple basics](chapter_15_Python_PyTest/ex_14_List_Tuple/98_Tuple.py) | Creating tuples, immutability (error on assignment) |
| [Tuple with mixed types](chapter_15_Python_PyTest/ex_14_List_Tuple/99_Mix_Tuple.py) | Tuple with int, str, bool, float; single-element tuple syntax |
| [List & Tuple examples](chapter_15_Python_PyTest/ex_14_List_Tuple/100_LIST_TUTPLE.py) | API URLs as tuple, converting tuple to list |
| [Tuple conversion](chapter_15_Python_PyTest/ex_14_List_Tuple/101_Tuple.py) | Shopping list tuple, converting tuple to list for modification |
| [Tuple iteration](chapter_15_Python_PyTest/ex_14_List_Tuple/102_Example.py) | `len()`, `in` operator, tuple from list, iterating with `for` |

### Set

| Example | Topic |
|---|---|
| [Set basics](chapter_15_Python_PyTest/ex_15_SET/103_SET.py) | Creating sets, duplicate elimination |
| [Set from list](chapter_15_Python_PyTest/ex_15_SET/104_SET.py) | Converting a list to a set to remove duplicates |
| [Set with mixed types](chapter_15_Python_PyTest/ex_15_SET/105_IQ.py) | Set with int, string, bool, float — `True` vs `1` deduplication |
| [Set union & interactions](chapter_15_Python_PyTest/ex_15_SET/106_SET_UNION_Interactions.py) | Set operations — union, intersection, difference |
| [Set iteration](chapter_15_Python_PyTest/ex_15_SET/107_IQ.py) | Creating a set from a list, iterating with `for` |
| [Set comprehension](chapter_15_Python_PyTest/ex_15_SET/108_IQ.py) | Set comprehension — `{x ** 2 for x in range(5)}` |
| [Frozen set](chapter_15_Python_PyTest/ex_15_SET/109_FrozenSET.py) | `frozenset` — immutable set, why `add()` fails |
| [Union Guide](chapter_15_Python_PyTest/ex_15_SET/UnionGuide.md) | Complete reference — operators vs methods, in-place operations, real-world test automation examples |

### Map and Filter

| Example | Topic |
|---|---|
| [Map basics](chapter_15_Python_PyTest/ex_16_MapAndFilter/110_Map.py) | `map()` with a named function — square each number |
| [Map with uppercase](chapter_15_Python_PyTest/ex_16_MapAndFilter/111_IQ.py) | `map()` to transform list of names to uppercase |
| [Map with lambda](chapter_15_Python_PyTest/ex_16_MapAndFilter/112_IQ.py) | `map()` with lambda — convert ms to seconds |
| [Filter basics](chapter_15_Python_PyTest/ex_16_MapAndFilter/113_Filter.py) | `filter()` with a named function — keep even numbers |
| [Filter with lambda](chapter_15_Python_PyTest/ex_16_MapAndFilter/114_REAL.py) | `filter()` with lambda — find FAIL test results |
| [Filter empty strings](chapter_15_Python_PyTest/ex_16_MapAndFilter/115_REAL_IQ.py) | `filter()` to remove empty strings from a list |

### Dictionary

| Example | Topic |
|---|---|
| [Dict basics](chapter_15_Python_PyTest/ex_17_Dictionary/116_Dict.py) | Creating dict, accessing/modifying values, `del`, iterating with `.items()`, `in` check |
| [Dict student info](chapter_15_Python_PyTest/ex_17_Dictionary/117.py) | Simple dict — name, age, address; modifying values |
| [Dict with nested data](chapter_15_Python_PyTest/ex_17_Dictionary/118_Dict_Multiple.py) | List of dicts with nested address dict — accessing nested values |
| [Dict list of students](chapter_15_Python_PyTest/ex_17_Dictionary/119_Dict.py) | Three student dicts in a list — accessing nested office addresses |
| [Dict from zip](chapter_15_Python_PyTest/ex_17_Dictionary/120_Dict.py) | Creating a dict from two lists using `dict(zip(keys, values))`, dict equality |

### Object-Oriented Programming (OOPs)

#### Class Basics & `self`

| Example | Topic |
|---|---|
| [Basic class](chapter_15_Python_PyTest/ex_18_OOPS_Python/01_Class_Python/121_OOps.py) | Class with attributes and methods — `talk()`, `sleep()`, `walk()`, instance creation |
| [Empty class](chapter_15_Python_PyTest/ex_18_OOPS_Python/01_Class_Python/122.py) | Minimal class structure — placeholder for future OOPs examples |
| [Self Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/01_Class_Python/ClassSelfGuide.md) | Complete beginner's guide to understanding `self` in Python classes |

#### Constructors

| Example | Topic |
|---|---|
| [Constructor Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/ConstructorGuide.md) | Complete beginner's guide to constructors — default, parameterized, and `__init__` |
| [Default constructor](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/124_Cons.py) | Default constructor that prints a message on object creation |
| [Create class](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/123_Create_class.py) | Basic class with method and manual attribute assignment |
| [Car with constructor](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/125_Car.py) | Parameterized constructor — brand, color, year, model |
| [Laptop (parameterized)](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/125_Laptop_withParameterisedconstructor.py) | Parameterized constructor with default `brand="Unknown"` |
| [Laptop (default)](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/126_Laptop_withdefcon.py) | True default constructor — all values set to defaults, modified after creation |
| [Book](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/127_Book.py) | Constructor that prints "Book is added!" on every object creation |
| [Dog default](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/128_Default_Const.py) | Default constructor with class-level attributes |
| [Dog parameterized](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/129_IQ.py) | Parameterized constructor — passing name at object creation |
| [Person with user input](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/130_IQ.user_input.py) | Constructor that takes user input for name, age, phone, occupation |
| [Baby](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/130_REAL.py) | Parameterized constructor — name passed and printed via method |
| [Calculator](chapter_15_Python_PyTest/ex_18_OOPS_Python/02_Constructor/131_REAL_Example.py) | Calculator class with default constructor and methods for add, sub, mul, div |

#### Instance, Local & Global Variables

| Example | Topic |
|---|---|
| [Variables Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/03_Instance_Variables/Variables_Assignments.md) | Practice assignments on instance, local, and global variables with real-world scenarios |
| [Instance variables](chapter_15_Python_PyTest/ex_18_OOPS_Python/03_Instance_Variables/132_IV.py) | Demonstrates global, class, instance, and local variable scope |
| [Employee salary](chapter_15_Python_PyTest/ex_18_OOPS_Python/03_Instance_Variables/133_IV_Assignement1.py) | Global `companyName`, instance `salary`, local `bonus` — HR scenario |
| [Shopping cart](chapter_15_Python_PyTest/ex_18_OOPS_Python/03_Instance_Variables/134_IV_Assignement2.py) | Global `tax_rate`, instance `items`, local `subtotal` — E-commerce scenario |

#### Encapsulation

| Example | Topic |
|---|---|
| [Complete Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/Encapsulation_Complete_Guide.md) | Comprehensive guide — ELI5, access levels, getters/setters, `@property`, where encapsulation is implemented in this repo |
| [Normal class](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/135_Normal_Class.py) | Basic class with public attributes — Car example |
| [Basic encapsulation](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/136_WEcap.py) | VWO login with hardcoded credentials — no access control |
| [Secure with env vars](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/137_WEcap_Secure.py) | VWO login using `.env` for credentials — `os.getenv()`, `os.name` |
| [Access modifiers intro](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/138_Ecap_Better.py) | Public, protected (`_`), and private (`__`) variable declaration |
| [Access modifiers detailed](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/139_AccessModifiers_Detailed.py) | Full walkthrough of public, protected, private with inheritance demo |
| [Bank account](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/140_Ecap.py) | Real-world bank class — public `balance`, private `account_number` with auth-gated access |
| [Home family](chapter_15_Python_PyTest/ex_18_OOPS_Python/04_Encapsulation/141_REAL.py) | Family-themed encapsulation — public `father`, protected `brother`, private `baby` |

#### Inheritance

| Example | Type | Description |
|---|---|---|
| [Complete Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/Inheritance_Complete_Guide.md) | All types | Comprehensive guide with diagrams, code, and real-world test automation examples |
| [Single Inheritance](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/143_SI.py) | Single | `BaseTest` → `LoginTest` — one child inherits from one parent |
| [Multiple Inheritance](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/144_MI.py) | Multiple | `TestHybrid(APIBase, DBBase)` — combining API auth + DB connection |
| [Multiple + MRO](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/145_MI_002.py) | Multiple | Method Resolution Order — which parent's method wins when names conflict |
| [Multilevel](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/146_ML.py) | Multilevel | `TestSuite` → `BaseTest` → `UITest` — grandparent → parent → child chain |
| [Hierarchical](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/147_HI.py) | Hierarchical | `BaseTest` → `LoginTest` + `SignupTest` — one parent, multiple children |
| [Hybrid](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/148_Hybrid.py) | Hybrid | Mix of multiple + multilevel — `C(A, B)` where `A(Base)` and `B(Base)` |
| [Real-world framework](chapter_15_Python_PyTest/ex_18_OOPS_Python/05_Inheritance/149_REAL.py) | Single + Hierarchical | `BaseTest(browser)` → `LoginTest` + `SignupTest` — test automation framework |

#### Polymorphism

##### Method Overloading

| Example | Topic |
|---|---|
| [Complete Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_OverLoading/Method_Overloading_Complete_Guide.md) | Comprehensive guide — what it is, Python vs Java, 4 simulation techniques (defaults, `*args`, `isinstance`, `None`), real-world examples |
| [Overloading attempt](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_OverLoading/150_MLoading.py) | Broken attempt — duplicate `add()` — last definition wins, first is erased |
| [Default param overloading](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_OverLoading/151_MLoading_Default_Param.py) | Python-style overloading via default parameter `lastname="Cheerala"` |
| [Real overloading](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_OverLoading/152_REAL_MLoading.py) | `add(a, b, c=10)` — handles 2 or 3 arguments with one method |
| [HTTP request with auth](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_OverLoading/153_IQ.py) | `make_http_request(url, auth=None)` — optional auth parameter |
| [TypeError demo](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_OverLoading/154_Test.py) | Shows `TypeError` when calling erased method — proves no true overloading |

##### Method Overriding

| Example | Topic |
|---|---|
| [Complete Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_Overriding/Method_Overriding_Complete_Guide.md) | Comprehensive guide — overriding vs overloading, `super()`, `__init__` override, real-world examples |
| [Basic override](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_Overriding/155_MOverride.py) | `LoginTest.run()` overrides `BaseTest.run()` — child replaces parent behavior |
| [Hierarchical override](chapter_15_Python_PyTest/ex_18_OOPS_Python/06_Polymorphism/Method_Overriding/156_MOverride2.py) | Same `run()` overridden in `LoginTest` + `APITest` — polymorphism in action |

#### Abstraction

| Example | Topic |
|---|---|
| [Complete Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/07_Abstraction/Abstraction_Complete_Guide.md) | Comprehensive guide — what it is, ABC/abstractmethod, abstraction vs encapsulation, real-world examples |
| [Animal contract](chapter_15_Python_PyTest/ex_18_OOPS_Python/07_Abstraction/157_Abs.py) | `Animal(ABC)` with abstract `sound()` — child must implement, `Dog` barks |
| [Loan contract](chapter_15_Python_PyTest/ex_18_OOPS_Python/07_Abstraction/158_Abs_Part1.py) | `Father(ABC)` with abstract `loan()` — child MUST return the loan |
| [Browser manager](chapter_15_Python_PyTest/ex_18_OOPS_Python/07_Abstraction/159_REAL_Example.py) | `BrowserManager(ABC)` — abstract `start()` + shared `stop()` method |
| [Car abstraction](chapter_15_Python_PyTest/ex_18_OOPS_Python/07_Abstraction/160_Hide_Abs.py) | `Car(Engine, GearBox)` — multiple abstract contracts, all must be implemented |
| [Abstract chain](chapter_15_Python_PyTest/ex_18_OOPS_Python/07_Abstraction/161.py) | `Browser(ExcelReader)` — abstract class inheriting abstract class, adding more contracts |

#### Static Keyword

| Example | Topic |
|---|---|
| [Static basics](chapter_15_Python_PyTest/ex_18_OOPS_Python/08_Static_Keyword/162_Static.py) | Class-level attributes (`statcourseName`, `mentor`) and `@staticmethod` — shared across all instances |
| [Static utility methods](chapter_15_Python_PyTest/ex_18_OOPS_Python/08_Static_Keyword/163_s.py) | `ExcelReader.readExcelFile()` and `MYSQLDBConnction.readMySQLFile()` as static utility methods used by `TC1` |

#### Exceptions

| Example | Topic |
|---|---|
| [NameError](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/164_Exceptions.py) | `NameError` — accessing an undefined variable `a` |
| [ZeroDivisionError](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/165_E1.py) | `ZeroDivisionError` — dividing by zero |
| [TypeError / ValueError](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/166_Ex.py) | `TypeError` (int + str) and `ValueError` (int("a")) |
| [IndexError](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/167_List.py) | `IndexError` — accessing list index out of range |
| [Infinite loop](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/168.py) | `while True` infinite loop — press Ctrl+C to stop |
| [User input division](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/169.py) | `ZeroDivisionError` from user-provided inputs |
| [Try-except basic](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/170.py) | `try`/`except ZeroDivisionError` — handling division by zero gracefully |
| [Multiple exceptions](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/171_Fix2.py) | Catching multiple exception types in a single `except` tuple |
| [Multiple except blocks](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/172_Fix.py) | Separate `except` blocks for `ValueError` and `ZeroDivisionError` |
| [Try-except-finally](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/173_Finally.py) | `finally` block — always executes regardless of exception |
| [Real-world HTTP error handling](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/174_Real.py) | `requests.get()` with `ConnectionError`, `Timeout`, and generic `Exception` handling |
| [Raise exception](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/175_Custom_Exception.py) | `raise Exception("not auth")` — guarding access with a custom error message |
| [Custom exception class](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/176_Exceptions.py) | `class InvalidAgeException(Exception)` — user-defined exception with age validation |
| [File I/O exception](chapter_15_Python_PyTest/ex_18_OOPS_Python/09_Exceptions/177_FIO.py) | `FileNotFoundError` — handling missing file when reading `test.json` |

#### OS Module

| Example | Topic |
|---|---|
| [OS basics](chapter_15_Python_PyTest/ex_18_OOPS_Python/10_OS_Module/178_OS.py) | `os.name`, `os.getcwd()`, `os.listdir()` — iterating and printing directory contents |
| [Path & makedirs](chapter_15_Python_PyTest/ex_18_OOPS_Python/10_OS_Module/179.py) | `os.path.join()` and `os.makedirs(exist_ok=True)` — creating nested folders safely |
| [Get env variable](chapter_15_Python_PyTest/ex_18_OOPS_Python/10_OS_Module/180_Env.py) | `os.getenv("TOKEN")` — reading environment variables (returns `None` if not set) |
| [Read env with dotenv](chapter_15_Python_PyTest/ex_18_OOPS_Python/10_OS_Module/181_Read_Env.py) | `load_dotenv()` + `os.getenv("TOKEN")` — loading `.env` file before reading variables |

#### Package & Module Imports

| Example | Topic |
|---|---|
| [Package import](chapter_15_Python_PyTest/ex_18_OOPS_Python/11_Package/182_Util.py) | `from package import util_module, util_module2` — importing from a custom package |
| [Package init](chapter_15_Python_PyTest/ex_18_OOPS_Python/11_Package/package/___init__.py) | `__init__.py` — marks a directory as a Python package |
| [Package module](chapter_15_Python_PyTest/ex_18_OOPS_Python/11_Package/package/util_module.py) | Module inside a package — reusable utility functions |
| [Package module 2](chapter_15_Python_PyTest/ex_18_OOPS_Python/11_Package/package/util_module2.py) | Second module inside the same package |
| [Normal dir util](chapter_15_Python_PyTest/ex_18_OOPS_Python/11_Package/normal_dir/util_normal.py) | Plain directory (no `__init__.py`) — cannot be imported as a package |

#### PyTest

| Example | Topic |
|---|---|
| [Installation Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/12_PyTest/PyTest_Installation_Guide.md) | Step-by-step install guide — venv setup, global vs venv interpreter, common pitfalls |
| [Usage Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/12_PyTest/PyTest_Usage_Guide.md) | Complete usage guide — naming conventions, fixtures, parametrization, best practices |
| [Simple test](chapter_15_Python_PyTest/ex_18_OOPS_Python/12_PyTest/test_183.py) | Basic pytest file — `test_check()` with `assert 3 == 4` |
| [Multiple tests](chapter_15_Python_PyTest/ex_18_OOPS_Python/12_PyTest/test_184.py) | Three test functions — `test_positive`, `test_positive2`, `test_negative` |

#### PIP vs UV

| File | Description |
|---|---|
| [PIP vs UV Complete Guide](chapter_15_Python_PyTest/ex_18_OOPS_Python/13_PIP/PIP_UV_CompleteGuide.md) | Detailed comparison — what PIP and UV are, where they are used, speed comparison, when to use each, side-by-side examples |
| [PIP vs UV Diagram](chapter_15_Python_PyTest/ex_18_OOPS_Python/13_PIP/pip%20vs%20uv%20in%20python.png) | Visual comparison of PIP and UV |

## Chapter 16: AI Agents with CrewAI

Hands-on CrewAI examples that build multi-agent QA teams — from a single analyst agent to a full bug-triage crew with three specialist agents.

| File | Description |
|---|---|
| [CrewAI Installation Guide](chapter_16_AI_Agent_Crew_AI/crewaiInstallationGuide.md) | Prerequisites, virtual environment setup, and installation verification |
| [PIP vs UV Complete Guide](chapter_16_AI_Agent_Crew_AI/PIP_UV_CompleteGuide.md) | Detailed comparison of PIP and UV package managers |
| [Running First CrewAgent — Issues & Fixes](chapter_16_AI_Agent_Crew_AI/running_first_CrewAgent.md) | Troubleshooting record of common CrewAI setup issues and their fixes |
| [Test Analyst Agent](chapter_16_AI_Agent_Crew_AI/test_01_analyst_AIAgent.py) | Single analyst agent that creates 5–10 test cases from a feature |
| [Test Analyst Agent (pytest)](chapter_16_AI_Agent_Crew_AI/test_02_analyst_AIAgent_pytest.py) | Same analyst agent wrapped as a pytest test |
| [Research & Write Crew](chapter_16_AI_Agent_Crew_AI/test_03_Research_Write_AIAgent.py) | Two-agent crew — researcher finds bug categories, writer produces a prevention checklist |
| [Bug Triage Crew (starter)](chapter_16_AI_Agent_Crew_AI/test_04_BugTraiging_Crew.py) | Starter template for the 3-agent bug triage crew |
| [Bug Triage Crew (production)](chapter_16_AI_Agent_Crew_AI/test_05_BugTraiging_Crew.prod.py) | Production triage crew — fetches a Jira ticket by ID and runs triage, root-cause, and test-strategy agents |
| [Environment Template](chapter_16_AI_Agent_Crew_AI/.env.example) | Sample `.env` with Groq, Jira, OpenAI, Anthropic, Cohere, and OpenRouter config |
| [CrewAI Architecture](chapter_16_AI_Agent_Crew_AI/CrewAI_Architecuture/) | Architecture diagrams for CrewAI agent setups |

### Run the Bug Triage Crew

```powershell
cd chapter_16_AI_Agent_Crew_AI
python test_05_BugTraiging_Crew.prod.py --bug-id KAN-110
```

Requires `GROQ_API_KEY` (and `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_BASE_URL` for the Jira-backed crew) in `.env` — copy from `.env.example`.

## Chapter 17: AI Agents with LangChain

A FastAPI server that exposes a LangChain pipeline as REST endpoints — a simple, runnable starting point for LangChain-based AI agents.

| File | Description |
|---|---|
| [LangChain API Server](chapter_10_LangChain_Project/app.py) | FastAPI app with a `prompt → LLM → output-parser` chain, health check, and `/chain/run` + `/chain/ollama` endpoints |

### Run Locally

```powershell
cd chapter_10_LangChain_Project
pip install fastapi uvicorn langchain langchain-core langchain-ollama langchain-community
python app.py
```

- API docs: http://localhost:8000/docs
- Defaults to `FakeListLLM` (no Ollama needed); uncomment the `ChatOllama` line and use `/chain/ollama` to run with a local model via [Ollama](https://ollama.com).

## Chapter 18: AI Agents with LangGraph (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will cover stateful, graph-based agent workflows with LangGraph.

## Chapter 19: LLM Evaluation (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will cover evaluating LLM outputs — correctness, hallucination, and quality metrics.

## Chapter 20: DeepEval Basics (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will introduce DeepEval — an open-source LLM evaluation framework.

## Chapter 21: DeepEval Framework (Todo)

> 🚧 *Placeholder — coming soon.*  
> This chapter will build a complete evaluation pipeline with the DeepEval framework.

## Overall Notes

Comprehensive reference notes covering key concepts across the repository.

| File | Description |
|---|---|
| [Bug Triage Notes](OverAll_Notes/BugTriage.md) | Notes on bug triage processes and best practices |
| [RAG Raw Notes](OverAll_Notes/RAGNotes_raw.md) | Raw notes on Retrieval-Augmented Generation |
| [RAG Understanding Guide](OverAll_Notes/RAGNotes_understanding.md) | Detailed textual explanation of RAG concepts |
| [RAG Complete Guide](OverAll_Notes/RAGCompleteGuide.md) | Comprehensive RAG guide with visual diagrams |
| [4X Advanced AI Tester Notes](OverAll_Notes/4X_Advanced_AI_TesterNotes.docx) | Advanced AI tester reference document |


## Contributing

Keep learning notes in their relevant chapter, include runnable examples where appropriate, and never commit credentials, generated reports, IDE settings, or build artifacts.
