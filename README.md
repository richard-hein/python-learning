# Python Fast-Track

A structured, hands-on Python learning journey focused on building practical software engineering and AI engineering skills.

This repository documents my progress from Python fundamentals to practical AI engineering, with exercises, code examples, notes, and projects.

The goal is not simply to learn Python syntax. It is to understand how Python works, write maintainable code, and apply it to real-world AI engineering problems.

---

## About This Learning Journey

I'm primarily focused on backend software engineering with **Java, Spring Boot, TypeScript, and Node.js**.

I'm learning Python as a supporting skill for AI engineering, particularly:

- Retrieval-Augmented Generation (RAG)
- Model Context Protocol (MCP)
- LLM integrations
- AI agents and agentic workflows
- Vector databases and semantic search
- Model customization and fine-tuning
- AI data preparation and evaluation

My team primarily uses **Express.js and TypeScript** for backend development and **Amazon Bedrock** for managed foundation-model inference and customization.

Therefore, this curriculum focuses on Python's strengths in the AI/ML ecosystem rather than treating Python as another general-purpose backend language I need to master.

I already have backend development experience, so this curriculum emphasizes Python-specific concepts and practical differences rather than unnecessarily repeating concepts I understand from Java and TypeScript.

## Learning Methodology

Each lesson follows a consistent learning process:

1. Learn one focused concept at a time.
2. Understand the underlying mechanics when important.
3. Compare Python concepts with Java and TypeScript.
4. Study practical AI engineering examples.
5. Complete exercises independently.
6. Review mistakes and improve the implementation.
7. Write short notes for future revision.

**Study target:** Approximately 20–30 minutes per focused session.

The priority is understanding and practical application, not rushing through lessons.

---

# Curriculum & Progress

## Phase 1 — Python Fundamentals

**Goal:** Develop confidence writing and understanding Python code.

| Lesson | Topic                                                 | Status    |
| ------ | ----------------------------------------------------- | --------- |
| 01     | Python Basics: Variables, Types, Conditions and Loops | Completed |
| 02     | Functions, Parameters, Return Values and Scope        | Completed |
| 03     | Collections: Lists, Tuples, Sets and Dictionaries     | Completed |
| 04     | Mutability, Immutability, References and Copying      | Completed |
| 05     | Unpacking and Enumerate                               | Completed |
| 06     | Exception Handling                                    | Completed |
| 07     | Modules, Packages and Imports                         | Completed |
| 08     | Classes, Objects, Constructors and `self`             | Next      |
| 09     | OOP: Inheritance, Composition and Polymorphism        | Planned   |
| 10     | Special Methods, Dataclasses and Properties           | Planned   |
| 11     | Type Hints and Modern Python Typing                   | Planned   |
| 12     | Iterators, Generators and Decorators                  | Planned   |

## Phase 2 — Practical Python Development

**Goal:** Understand Python's development ecosystem and acquire the language skills needed for AI engineering.

| Lesson | Topic                                                  | Status      |
| ------ | ------------------------------------------------------ | ----------- |
| 13     | Virtual Environments, pip and Dependency Management    | Completed   |
| 14     | Project Structure and Configuration Management         | Completed   |
| 15     | File Handling, JSON and CSV                            | Completed   |
| 16     | Environment Variables and Secrets                      | Completed   |
| 17     | HTTP Requests and REST API Integration                 | Completed   |
| 18     | Asynchronous Programming: async, await and Event Loops | In Progress |
| 19     | Concurrency: Threading, Multiprocessing and asyncio    | Planned     |
| 20     | Logging, Debugging and Testing with pytest             | Planned     |

## Phase 3 — Python Backend Development

**Goal:** Understand how Python backend services work and retain the ability to build separate Python services when needed.

This phase is currently deprioritized because the main application backend will use Express.js and TypeScript.

| Lesson | Topic                                          | Status                |
| ------ | ---------------------------------------------- | --------------------- |
| 21     | FastAPI Fundamentals and Routing               | Partially Completed   |
| 22     | Pydantic, Validation and Serialization         | Core Concepts Covered |
| 23     | Dependency Injection and Application Structure | Partially Completed   |
| 24     | Database Integration and SQLAlchemy            | Planned               |
| 25     | Middleware, Lifespan and Background Tasks      | Planned               |

### FastAPI Progress — Resume Point

FastAPI learning is paused, not abandoned.

**Concepts already covered:**

- Creating a FastAPI application.
- Defining API endpoints and HTTP methods.
- Integrating Pydantic models with request bodies.
- Automatic request validation.
- Field constraints using `Field()`.
- Email validation using `EmailStr`.
- FastAPI's automatic validation error responses (HTTP 422).
- Dependency Injection using `Depends()`.
- Dependency providers and dependency resolution.
- Dependency caching within a single request.
- Constructor injection and loose coupling.
- Basic nested dependency concepts.

**Where we left off:**

- We introduced nested dependencies but haven't completed a practical implementation.
- We started asynchronous programming with `async def`, `await`, and `asyncio`.
- We haven't completed the first async exercise yet.

**When resuming FastAPI:**

1. Finish the pending async exercise.
2. Understand nested dependencies and dependency graphs.
3. Explore FastAPI-specific async behavior.
4. Learn middleware, application lifespan, and background tasks.
5. Explore database integration when a practical use case requires it.

Avoid repeating basic backend concepts such as REST, DTO separation, request validation principles, and dependency injection fundamentals unless a Python-specific difference requires deeper explanation.

---

## Phase 4 — Data Processing for AI Engineering

**Goal:** Learn how to prepare, inspect, transform, and validate datasets for AI applications and model customization.

| Lesson | Topic                                           | Status  |
| ------ | ----------------------------------------------- | ------- |
| 26     | NumPy Fundamentals                              | Planned |
| 27     | Pandas Fundamentals                             | Next    |
| 28     | Data Cleaning and Transformation                | Planned |
| 29     | Working with CSV, JSONL and Structured Datasets | Planned |
| 30     | Dataset Preparation for Model Customization     | Planned |
| 31     | Training and Validation Dataset Splitting       | Planned |

## Phase 5 — Large Language Model Fundamentals

**Goal:** Understand how LLMs work before building applications around them.

| Topic                                 | Status  |
| ------------------------------------- | ------- |
| Tokens and Tokenization               | Planned |
| Embeddings and Vector Representations | Planned |
| Transformer Architecture              | Planned |
| Attention Mechanism                   | Planned |
| Model Inference and Sampling          | Planned |
| Context Windows and Quantization      | Planned |
| Foundation Models and Model Families  | Planned |

## Phase 6 — Hugging Face and Model Customization

**Goal:** Understand the model ecosystem and learn the fundamentals behind fine-tuning, while prioritizing Amazon Bedrock for practical managed customization.

| Topic                                    | Status  |
| ---------------------------------------- | ------- |
| Hugging Face Hub and Transformers        | Planned |
| Hugging Face Datasets                    | Planned |
| Understanding Pretrained Models          | Planned |
| Supervised Fine-Tuning (SFT)             | Planned |
| LoRA and QLoRA Fundamentals              | Planned |
| PEFT                                     | Planned |
| Training Parameters and Evaluation       | Planned |
| Understanding Ollama and Local Inference | Planned |

Deep PyTorch internals and building training infrastructure from scratch are not current priorities.

## Phase 7 — Amazon Bedrock

**Goal:** Learn how to use AWS-managed foundation models and customization capabilities in real applications.

| Topic                               | Status  |
| ----------------------------------- | ------- |
| Amazon Bedrock Fundamentals         | Planned |
| Foundation Model Inference          | Planned |
| Bedrock APIs and SDK Integration    | Planned |
| Model Customization and Fine-Tuning | Planned |
| S3 Training Data Preparation        | Planned |
| IAM Roles and Permissions           | Planned |
| Custom Model Evaluation             | Planned |
| Bedrock Knowledge Bases             | Planned |
| Bedrock Agents and Guardrails       | Planned |
| Cost, Quotas and Model Selection    | Planned |

Practical focus: managed model inference, supported customization methods, dataset preparation, model evaluation, and integration with the company's AI applications.

## Phase 8 — Retrieval-Augmented Generation (RAG)

**Goal:** Understand and build practical RAG systems.

| Topic                           | Status  |
| ------------------------------- | ------- |
| RAG Architecture                | Planned |
| Document Loading and Processing | Planned |
| Chunking Strategies             | Planned |
| Embeddings                      | Planned |
| Vector Databases                | Planned |
| Similarity Search               | Planned |
| Metadata Filtering              | Planned |
| Hybrid Search                   | Planned |
| Reranking                       | Planned |
| RAG Evaluation                  | Planned |
| Production RAG Architecture     | Planned |

## Phase 9 — MCP and Agentic Engineering

**Goal:** Understand how AI applications interact with tools, external systems, and multi-step workflows.

| Topic                                     | Status  |
| ----------------------------------------- | ------- |
| MCP Architecture: Host, Client and Server | Planned |
| MCP Tools, Resources and Prompts          | Planned |
| STDIO and Streamable HTTP                 | Planned |
| MCP Sessions and Lifecycle                | Planned |
| MCP Authentication and Security           | Planned |
| LLM Tool Calling                          | Planned |
| Agent Architecture                        | Planned |
| State and Memory                          | Planned |
| Multi-step Agent Workflows                | Planned |
| LangGraph Fundamentals                    | Planned |
| Human-in-the-Loop Workflows               | Planned |

## Phase 10 — Production AI Engineering

**Goal:** Build reliable, secure, and maintainable AI-powered applications.

| Topic                                           | Status  |
| ----------------------------------------------- | ------- |
| Express + TypeScript AI Integration             | Planned |
| Bedrock Integration in Node.js                  | Planned |
| Streaming LLM Responses                         | Planned |
| RAG Integration with Backend Services           | Planned |
| AI Application Authentication and Authorization | Planned |
| Prompt Injection and AI Security                | Planned |
| Evaluation and Observability                    | Planned |
| Reliability, Retries and Error Handling         | Planned |
| Docker and Deployment                           | Planned |
| Production AI Architecture                      | Planned |

---

# Primary Technology Stack

| Area                | Technology                   |
| ------------------- | ---------------------------- |
| Primary backend     | Java, Spring Boot            |
| Application backend | TypeScript, Node.js, Express |
| AI/ML programming   | Python                       |
| AI model platform   | Amazon Bedrock               |
| Data processing     | NumPy, Pandas                |
| Model ecosystem     | Hugging Face                 |
| RAG                 | Embeddings, Vector Databases |
| Agentic engineering | MCP, LangGraph               |
| Database            | PostgreSQL                   |
| Infrastructure      | Docker, AWS                  |

# Learning Philosophy

The objective is to become a strong software engineer who can understand both traditional backend engineering and modern AI systems.

I don't want to learn frameworks just for the sake of knowing them.

I want to understand:

- How things work internally.
- Why particular technologies exist.
- When to use one approach over another.
- How to build maintainable systems.
- How to integrate AI capabilities into real-world applications.

**The long-term goal is to combine strong backend engineering fundamentals with practical AI engineering skills.**
