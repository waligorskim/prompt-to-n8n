# prompt-to-n8n

This repository acts as a knowledge base and instruction set for an AI agent to build n8n workflows from prompts.

## Structure

- `prompts/`: Contains the system instructions for the AI.
  - `search_strategy.md`: How to find existing templates before building.
  - `workflow_creation.md`: Rules for generating the valid JSON workflow.
- `templates/`: A collection of reference JSON workflows (User provided).
- `knowledge_base/`: Documentation on nodes and best practices.
- `scripts/`: Helper scripts.

## Usage

When asking the agent to create a workflow:
1.  **Search First**: The agent consults `prompts/search_strategy.md`.
2.  **Consult Knowledge**: The agent checks `knowledge_base/` for best practices.
3.  **Generate**: The agent uses `prompts/workflow_creation.md` to format the output.
