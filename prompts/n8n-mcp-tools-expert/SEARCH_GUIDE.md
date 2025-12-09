# Node Discovery Guide

Effective search and retrieval of node information is the first step in building n8n workflows.

## Tools Overview

*   `search_nodes`: Semantic search for nodes.
*   `list_nodes`: List all available nodes (categories).
*   `get_node_essentials`: Lightweight node schema (inputs, outputs, main parameters).
*   `get_node_info`: Full node schema (all descriptions, types, validation rules).

## Search Strategy

### 1. Broad Search
Use `search_nodes` with keywords describing the *action* or *service*.
*   `search_nodes(query="send email")`
*   `search_nodes(query="google sheets")`

### 2. Inspect Results
The search results provide:
*   `displayName`: Human-readable name.
*   `name`: The `nodeType` (e.g., `n8n-nodes-base.gmail`).
*   `description`: What it does.

### 3. Retrieve Schemas
**Crucial DecisionPoint**:
*   **Most of the time**: Use `get_node_essentials(nodeType="...")`. This returns ~5KB of data, sufficient for 90% of configuration tasks.
*   **Deep Dive**: Use `get_node_info(nodeType="...")` ONLY if you need to understand complex nested parameters or obscure settings. This can return ~100KB, which consumes context window.

## Example Flow

```python
# User wants to post to Slack
results = search_nodes(query="slack")
# found "n8n-nodes-base.slack"

# Get details
schema = get_node_essentials(nodeType="n8n-nodes-base.slack")
# Schema reveals "authentication", "resource", "operation" inputs.
```
