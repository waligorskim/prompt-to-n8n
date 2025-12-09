# Workflow Management Guide

Managing the full lifecycle of a workflow involves creation, updates, and testing.

## Tools
*   `create_workflow`
*   `update_workflow`
*   `activate_workflow` / `deactivate_workflow`

## Workflow Planning Strategy

Before invoking `create_workflow`, adopt the "Superpowers" planning cycle:

1.  **Brainstorm**: List the logical steps in natural language (e.g., "Watch RSS, summarize with AI, post to Slack").
2.  **Resource Check**: Use `search_nodes` to map each step to a specific n8n node type (e.g., `n8n-nodes-base.rssFeed`, `n8n-nodes-base.openAi`, `n8n-nodes-base.slack`).
3.  **Draft**: specific the data flow and mapping.
4.  **Implementation**: Execute the creation commands.

## Operation Types
The tools support ~15 operation types, including:
*   `create`: Initialize a new blank workflow.
*   `update_nodes`: Batch update nodes.
*   `update_connections`: Modify the link between nodes.
*   `delete`: Remove components.

## AI Connection Types
When connecting nodes, use one of the 8 connection types:
*   `main`: Standard data flow.
*   `main-index`: For specific output indexes (e.g., IF node true/false).
*   `ai_tool`: Connecting an AI agent to a tool.
*   `ai_memory`: Connecting memory to an agent.
*   [List to be expanded based on specific schema]

## Best Practices
1.  **Iterative Build**: Add 1-2 nodes, validate, then add more.
2.  **Naming**: Use descriptive node names.
3.  **Layout**: n8n workflows have a visual layout. Tools often auto-position, but be aware of logical flow.

## Example Sequence
1.  `create_workflow(name="My Automator")` -> returns `workflowId`.
2.  `update_workflow(id=..., nodes=[...], connections={...})`.
3.  `validate_workflow(id=...)`.
