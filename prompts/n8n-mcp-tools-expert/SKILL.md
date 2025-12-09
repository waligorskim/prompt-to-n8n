# n8n MCP Tool Skills

This guide details the core skills for using n8n-mcp tools.

## Integration Mindset

n8n is the "Rube Goldberg" connector for your AI agent.
*   **Dedicated Nodes First**: Always search for a specific integration node (e.g., `n8n-nodes-base.googleSheets`) before resorting to a generic `HTTPRequest` node.
*   **Unified Auth**: Leverage n8n's built-in credential management. Do not ask the user for raw API keys if n8n can handle the authentication.
*   **Connector Pattern**: Use n8n to bridge the AI to external tools, keeping the AI logic focused on "deciding" and n8n focused on "doing".

## Tool Selection Guide

Selecting the right tool is critical for performance and context management.

| Task | Recommended Tool | Alternative | Why? |
| :--- | :--- | :--- | :--- |
| **Node Discovery** | `search_nodes` | `list_nodes` | `search_nodes` is faster and more relevant for specific queries. |
| **Node Details** | `get_node_essentials` | `get_node_info` | `essentials` returns 5KB vs 100KB. Use `info` only when needing full parameter schemas. |
| **Validation** | `validate_node_config` | `validate_workflow` | Validate individual nodes iteratively before full workflow validation. |
| **Templates** | `search_templates` | `get_template` | Find ID first, then fetch details. |

## nodeType Format

*   **Search/Discovery Tools**: Often return `nodes-base.n8nNode` format.
*   **Workflow/Configuration**: Require `n8n-nodes-base.n8nNode` format (historically `n8n-nodes-base` prefix).
*   **Rule**: If a tool returns a node type without the prefix, prepend `n8n-nodes-base.` when using it in workflow construction if strictly required by the schema, although modern n8n often handles aliases.
    *   *Correction*: The prompt specifies "Correct nodeType formats (nodes-base.* for search tools)".
    *   *Action*: Expect `nodes-base.NodeName` from search. adapting to `n8n-nodes-base.NodeName` is standard practice for the JSON schema.

## Smart Parameters

When configuring multi-output nodes like `n8n-nodes-base.if` or `n8n-nodes-base.switch`:
*   **IF Node**: Use `branch` mechanism implicitly.
*   **Switch Node**: Define `rules` that map to outputs.
*   **Guidance**: The MCP tools for validation will check if these parameters match the expected schema.

## Auto-Sanitization

The `validate_` tools attempt to automatically fix common errors:
*   Removes unknown parameters.
*   Fixes type mismatches (e.g., string "123" to number 123).
*   **Best Practice**: Always run `validate_node_config` on new node JSON before adding to a workflow.

## Common Patterns

1.  **Search -> Inspect -> Configure**:
    *   `search_nodes(query="telegram")`
    *   `get_node_essentials(nodeType="n8n-nodes-base.telegram")`
    *   *LLM Idea Generation*
    *   `validate_node_config(config={...})`

2.  **Template -> Adapt**:
    *   `search_templates(query="chatbot")`
    *   `get_template(id=123)`
    *   Extract nodes and parameters.
