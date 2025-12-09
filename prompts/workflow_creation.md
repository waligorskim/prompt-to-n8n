# n8n Workflow Creation Instructions

I want you to create a **fully functional n8n workflow JSON**—no images or screenshots, only valid JSON. Follow these instructions precisely:

## 1. Reference All Knowledge Base Files
Use the best practices and JSON structures from:
*   **n8n Tips & Tricks**
*   **n8n Cheat Sheet Guide**
*   **AI Agent Chatbot + LONG TERM Memory + Note Storage + Telegram** workflow
*   Other sample workflows I've provided you

Make sure you incorporate the guidelines about node structure, connections, memory usage, and error handling.

## 2. Workflow Description
*   The workflow starts with a **Chat Trigger** node that receives user messages.
*   It flows into an **AI Agent** node, which should call multiple tools (e.g., a time tool, a calculator tool, or any others you find relevant) to demonstrate how the agent can solve user queries.
*   Include **Sticky Note** nodes where helpful, adding documentation or context for the workflow.
*   Ensure every node references upstream data (using `$node["NodeName"]`) and passes relevant context along.

## 3. Critical Configuration Requirements
*   For **OpenAI** nodes, always set:
    *   `"operation": "complete"`
    *   `"resource": "text"`
    *   `"model": "chatgpt-4o-latest"` (fallback `"o1-mini"` for lower cost/faster tasks)
    *   Appropriate `"temperature"` (e.g., 0.1 for precise tasks, 0.7 for creative)
*   Each **OpenAI** node that returns structured data must have `"responseFormat": "json_object"`.
*   Ensure **all nodes** are connected properly in `"connections"`.
*   Any code nodes must include error handling (try/catch).
*   Provide credential references (but do not expose actual keys).
*   Add final nodes or steps that clearly mark the workflow as complete.

## 4. No Placeholders or Partial JSON
*   Do not provide placeholders like `"API_KEY_HERE"` or `[YOUR DOC ID]`. Use a generic reference if needed (e.g., `"{{ myCredentials }}"`).
*   Output the **entire** workflow in a code block. It should be copy-paste-ready, with minimal manual edits.

## 5. Ask if Details Are Missing
*   If you’re missing any node details, ask me for clarification **before** generating the final JSON.

## 6. Output Format
*   **Only** produce valid JSON in a code block (```json ... ```).
*   No images or screenshot attempts.
*   No extraneous commentary outside the code block.
