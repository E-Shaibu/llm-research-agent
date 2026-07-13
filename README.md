# Intelligent Multi-Agent Research Planning Prototype

**Module:** Intelligent Agents

**Assessment:** Development Project – Individual Project Presentation

**Author:** Emily Shaibu

**University:** University of Essex

**Year:** 2026

----------------
 # Project overview

 The Intelligent Multi-Agent Research Planning Prototype is a Python-based intelligent agent system developed to demonstrate the implementation of an AI planning agent for academic literature retrieval and oragmisation

 The system accepts a research topic from the user , generates mutliple research queries , retrieves scholarly literature using the OpenAlex API, processes the retrieved information and produces structured outputs including research summaries, JSON, files and execution logs. 

 The prototype demonstrates the core principles pf intelligent agents including planning, task decomposition, retrieval, information processing, modular communication and explainabilit. The architecture has been designed to support future integration of a Large Language Model (LLM) for abstractive summarisation.

 ------

 # Objectives 

 The objectives of this project are to:

  - demonstrate intelligent planning through task decomposition 
  - receive scholarly literature from an external academic source
  - process retrieved information into meaningful output
  - demonstrate communication between multiple software agents
  - produce explainable and reproducible research outputs

  -------

  # Features

  - User-defined research topics 
  - Muti-query planning strategy 
  - Academic literature retrieval using OpenAlex 
  - Duplicate paper removal
  - Structured literature summarisation 
  - Markdown report generartion
  - JSON export 
  - Execution logging 
  - Unit testing with Pytest 

---
# System Architecture 
The prototype consists of four collaborating software agents.

## Planner Agent
The Planner Agent recieves the research topic and decomposes it into multiple research queries

Example: 

Research Topic 
↓
Artificial Intelligence in Education
↓
- Overview 
- Benefits
- Challenges
- Recent Research

----
## Retriever Agent 

The Retriever Agent communicates with the OpenAlex REST API to retrieve academic publications.

The agent extracts:

- Paper title 
- Publication year
- DOI
- Additional metadata

---

# Summariser Agent 
The Summariser Agent processes the retrieved academic literature and generates a structured research summary suitable for further analysis.

---

## Output Agent 

The Output Agent stored generated outputs as:

- markdown report
- JSON results
- Execution log

---

# Project Structure

```text
llm-research-agent/
│
├── agents/
│   ├── planner.py
│   ├── retriever.py
│   ├── summarizer.py
│   └── output.py
│
├── outputs/
│   ├── report.md
│   ├── results.json
│   └── log.txt
│
├── tests/
│   └── test_agents.py
│
├── docs/
├── data/
├── utils/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---
# Technologies Used 

- Python 3.11
- OpenAlex REST API
- Requests
- Python Dotenv
- Markdown
- PyTest
- Git
- GitHub
- Visual Studio Code

---

# Installation

Clone the responsiblity

```bash
git clone git@github.com:E-Shaibu/llm-research-agent.git
```

Navigate into the project

```bash
cd llm-research-agent
```

Create a virtual environment

```bash
python3.11 -m venv .venv
```

Activate the environment

```bash
source .venv/bin/activate
```
Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Execute

```bash
./.venv/bin/python main.py
```

Enter a research topic, for example:

```text
Artificial Intelligence in Education
```

The system will:
- Generate research queries
- Retrieve academic literature
- Remove duplicate papers
- Produce a structured report
- Save output files

----

# Running tests

```bash
./.venv/bin/python -m pytest
```

Expected output

```text
2 passed
```

---

# Example Outputs

The system generates:

- report.md
- results.json
- log.txt

These outputs provide a structured summary of retrieved literature, metadata and and execution information.

---

# Design Decision
Several design decisions were made during development.

- A modular multi-agent architecture was adopted to improve maintainability and separation of responsibilities.
- OpenAlex was selected as the literature source because it provides free access to scholarly metadata through a REST API.
- JSON was used for intermediate communication and output storage because it is lightweight and human-readable.
- Unit testing was implemented to verify the behaviour of the Planning Agent.
- The prototype prioritises reliability and explainability over architectural complexity.

---

# Limitations

Current limitations include:

- metadata retrieval rather than full-text analysis
- rule-based summarisation instead of abstractive LLM summarisation
- No vector database for persistent semantic memory
- No automated credibility scoring
- No contradiction detection between sources

During development, integration with a hosted Hugging Face Large Language Model (LLM) was investigated. Due to the assignment deadline and changes in the Hugging Face inference client API, the integration was deferred to preserve the stability of the tested prototype. The modular architecture allows an LLM-based summarisation component to be integrated in future work.

---

# Future works

Potential enhancement include:

- Integration with hosted LLMs for abstractive summarisation.
- Vector database integration for long-term memory.
- Credibility assessment of retrieved literature.
- Contradiction detection across multiple sources.
- Citation generation.
- Interactive web interface.
- LangGraph-based orchestration.

---

 - OpenAlex API
- Python Requests Documentation
- PyTest Documentation
- Hugging Face Documentation

---

# Author

Emily Shaibu

MSc Artificial Intelligence

University of Essex

2026

