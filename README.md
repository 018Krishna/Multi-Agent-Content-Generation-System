Project Documentation

Problem Statement

The objective is to design a modular, agentic automation system capable of transforming raw, unstructured product data into structured, machine-readable content pages (FAQ, Product Page, Comparison). The system must utilize a multi-agent workflow to normalize data, generate user-centric questions, fabricate competitor data, and assemble final JSON outputs without relying on monolithic scripts.

Solution Overview

This solution implements a Deterministic Agentic Framework using pure Python. It avoids the unpredictability of probabilistic LLMs for the structural logic, ensuring 100% type safety and consistent output formats.

The architecture separates concerns into three layers:

The Agent Layer: Specialized workers (Ingest, Ideation, Competitor, Publishing) responsible for distinct phases of the pipeline.

The Skill Layer (Logic Blocks): A library of reusable transformation functions (ContentLogic) that agents call to process specific data attributes (e.g., currency formatting, safety classification).

The Template Layer: Strict schema definitions (Templates) that govern the final JSON structure.

Scopes & Assumptions

Scope: The system currently handles the "GlowBoost Vitamin C Serum" dataset but is designed to handle any product adhering to a similar key-value input structure.

Assumption: Input data contains at least "Product Name", "Price", and "Side Effects" keys.

Assumption: The "competitor" generation is currently rule-based for demonstration, but the architecture supports swapping this agent for a database lookup or LLM query agent in the future.

System Design

1. Orchestration Graph (DAG)

The AutomationSystem class acts as the central orchestrator, managing a linear dependency graph:

Ingest Node: Raw Dict → DataIngestAgent → ProductModel (Internal Schema)

Parallel Context Generation:

ProductModel → IdeationAgent → List

$$Q&A$$

CompetitorAgent → ProductModel (Rival)

Assembly Node: All Assets → PublishingAgent → JSON Files

2. Agent Boundaries

1. DataIngestAgent

Responsibility: Sanitization & Type Conversion

Input: Raw Dict

Output: ProductModel

2. IdeationAgent

Responsibility: Content expansion & Heuristics

Input: ProductModel

Output: List[Dict] (Q&A)

3. CompetitorAgent

Responsibility: Context creation

Input: None

Output: ProductModel (Rival)

4. PublishingAgent

Responsibility: Formatting & Templating

Input: Models + Data

Output: JSON String

3. Data Flow & Abstraction

Internal Model: A Python dataclass (ProductModel) is used as the single source of truth. This prevents "stringly typed" errors where agents pass loose dictionaries.

Logic Abstraction: Business logic (e.g., "If side effects contain 'burn', label as High Caution") is encapsulated in ContentLogic. Agents apply this logic, they do not contain it. This satisfies the "Reusable Logic Blocks" requirement.

4. Templating Strategy

Templates are defined as code-as-schema within the Templates class. This approach allows for:

Dynamic injection of logic results (e.g., SEO slugs).

Conditional rendering based on product attributes.

Strict adherence to Schema.org standards (for FAQs).