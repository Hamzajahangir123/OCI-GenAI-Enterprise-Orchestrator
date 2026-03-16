# OCI GenAI Enterprise Orchestrator

[![Oracle AI](https://img.shields.io/badge/Oracle-OCI%20GenAI-F80000.svg)](https://www.oracle.com/artificial-intelligence/generative-ai/)
[![Database](https://img.shields.io/badge/Oracle%20Database-23ai%20Vector%20Search-F80000.svg)](https://www.oracle.com/database/23ai/)
[![Agentic AI](https://img.shields.io/badge/AI-Agentic%20Workflows-blue.svg)](#)

An enterprise-grade orchestration framework designed for **Oracle Cloud Infrastructure (OCI)**. This suite demonstrates high-stakes AI Solution Engineering by integrating Generative AI, high-performance Vector Search, and autonomous agentic reasoning.

## 🏗️ Technical Architecture

The orchestrator leverages the **OCI AI Stack** to deliver secure, scalable, and factually grounded intelligence:

```mermaid
graph TD
    User([Business Query]) --> Gateway[OCI API Gateway]
    Gateway --> Orchestrator[Agentic Orchestrator]
    Orchestrator --> LLM[OCI Generative AI: Llama 3 / Command R]
    Orchestrator --> RAG[Hybrid RAG Engine]
    RAG --> VectorDB[(Oracle Database 23ai: Vector Search)]
    RAG --> ObjectStore[(OCI Object Storage)]
    Orchestrator --> Tools[OCI Expert Tool Registry]
    Tools --> DataFlow[OCI Data Flow]
    Tools --> Functions[OCI Functions]
    Orchestrator --> Response[Enterprise Response]
    Response --> User
```

## 🧠 Core Capabilities

### 1. OCI Generative AI Integration
Seamless integration with OCI's managed GenAI service, supporting state-of-the-art models like **Llama 3**, **Command R**, and **Embed-English/Multilingual**.

### 2. Oracle Database 23ai Vector Search
Utilizes the native **Vector Data Type** and **HNSW/IVF indexes** in Oracle Database 23ai to perform high-speed semantic similarity searches directly within the enterprise database.

### 3. Agentic Multi-Step Reasoning
Implements **LangGraph-driven workflows** that allow the AI to autonomously plan, execute OCI Functions, and refine its output based on real-time data observations.

### 4. Hybrid RAG (Retrieval-Augmented Generation)
Combines structured data from Oracle Autonomous Database with unstructured data from OCI Object Storage to provide comprehensive, context-aware answers.

## 🚀 Professional Setup

### Prerequisites
- OCI Tenancy with GenAI Service enabled.
- Oracle Database 23ai instance.
- Python 3.10+

### Installation
```bash
git clone https://github.com/Hamzajahangir123/OCI-GenAI-Enterprise-Orchestrator.git
cd OCI-GenAI-Enterprise-Orchestrator
pip install -r requirements.txt
```

### Configuration
Update the `config/oci_config.yaml` with your OCI credentials and database connection strings.

## 🧪 Technical Deep Dive
Explore the `src/` directory for implementation details on:
- **`src/llm/`**: OCI GenAI service wrappers.
- **`src/vector/`**: Oracle 23ai Vector Search PL/SQL and Python integration.
- **`src/agents/`**: LangGraph agent definitions.

---
*Architected by Hamza Jahangir | Enterprise Architect @ Oracle.*
