"""AI Agent Memory Directory - curated registry.

A catalog of **memory systems for AI agents** - libraries and services that give
LLM agents long-term, persistent, and/or graph-structured memory across turns
and sessions: general memory frameworks, knowledge-graph memory, and managed
memory services.

This is a focused, fast-moving space - it is distinct from a vector-database or
RAG-framework list (those store/retrieve documents; these manage an agent's
evolving memory/state). Each entry records: name, org, category, whether it is
open source, its license (or "Proprietary"), a short note, and a canonical link
(GitHub repo for OSS, homepage for hosted services). Uncertain licenses/entries
are omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    memory_framework = "memory_framework"
    knowledge_graph_memory = "knowledge_graph_memory"
    managed_service = "managed_service"

    @property
    def label(self) -> str:
        return {
            "memory_framework": "Memory Frameworks (open source)",
            "knowledge_graph_memory": "Knowledge-Graph Memory",
            "managed_service": "Managed Memory Services",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage for hosted services
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated, public agent-memory systems (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Memory frameworks (open source) ---
    Tool("Mem0", "mem0ai", Category.memory_framework,
         "https://github.com/mem0ai/mem0", True, "Apache-2.0",
         note="Memory layer for AI agents/assistants with pluggable stores.",
         tags=("memory-layer", "python", "popular")),
    Tool("Letta", "Letta", Category.memory_framework,
         "https://github.com/letta-ai/letta", True, "Apache-2.0",
         note="Stateful agents with long-term memory (formerly MemGPT).",
         tags=("stateful", "memgpt")),
    Tool("Zep", "Zep", Category.memory_framework,
         "https://github.com/getzep/zep", True, "Apache-2.0",
         note="Memory server for assistants: chat history, summaries, retrieval.",
         tags=("server", "chat-history")),
    Tool("LangMem", "LangChain", Category.memory_framework,
         "https://github.com/langchain-ai/langmem", True, "MIT",
         note="Long-term memory utilities for agents in the LangChain ecosystem.",
         tags=("langchain", "long-term")),
    Tool("Khoj", "Khoj", Category.memory_framework,
         "https://github.com/khoj-ai/khoj", True, "AGPL-3.0",
         note="Personal AI / second brain with memory over your notes & docs.",
         tags=("second-brain", "personal")),
    Tool("org-brain-generator", "Teleion Labs", Category.memory_framework,
         "https://github.com/Amarel-Taylor-Scott/org-brain-generator", True, "MIT",
         note="Pure-stdlib composable Analog 0-100 Epistemic Org Brain generator with 37+ CLI subcommands, bidirectional Markdown/Obsidian vault sync, and zero-dependency STDIO + HTTP /mcp/v1 MCP server.",
         tags=("org-brain", "epistemic", "obsidian", "mcp", "stdlib")),

    # --- Knowledge-graph memory ---
    Tool("Graphiti", "Zep", Category.knowledge_graph_memory,
         "https://github.com/getzep/graphiti", True, "Apache-2.0",
         note="Temporal knowledge-graph memory for agents (real-time updates).",
         tags=("temporal", "graph")),
    Tool("Cognee", "Topoteretes", Category.knowledge_graph_memory,
         "https://github.com/topoteretes/cognee", True, "Apache-2.0",
         note="Agent memory via knowledge graphs and ECL (extract-cognify-load) pipelines.",
         tags=("graph", "pipelines")),

    # --- Managed memory services ---
    Tool("Mem0 Platform", "mem0ai", Category.managed_service,
         "https://mem0.ai", False, "Proprietary",
         note="Hosted, managed version of the Mem0 memory layer.",
         tags=("hosted", "api")),
    Tool("Zep Cloud", "Zep", Category.managed_service,
         "https://www.getzep.com", False, "Proprietary",
         note="Managed memory service (incl. Graphiti-based knowledge graphs).",
         tags=("hosted", "graph")),
    Tool("Letta Cloud", "Letta", Category.managed_service,
         "https://www.letta.com", False, "Proprietary",
         note="Hosted platform for deploying stateful, memory-equipped agents.",
         tags=("hosted", "agents")),
    Tool("Teleion Labs Analog Org Brain & Policy Contradiction Shield", "Teleion Labs", Category.managed_service,
         "https://teleionlabs.com", False, "Proprietary",
         note="Hosted Analog 0-100 Epistemic Org Brain and Policy Contradiction Shield scoring Confidence, Signal Strength, and Contention across organizational memory.",
         tags=("hosted", "org-brain", "epistemic", "contradiction-shield", "mcp")),
]
