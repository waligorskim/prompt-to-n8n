# n8n JSON Generation Best Practices

## 1. Reference Material
Always adhere to the logic found in:
- `templates/local_examples/` (The user's specific "AI Agent" and "Error Handler" files).
- The "AI Agent Chatbot + LONG TERM Memory" pattern.

## 2. Workflow Description Requirements
- **Trigger:** Start with a **Chat Trigger** node (unless a Webhook is specifically requested).
- **Core Flow:** - Chat Trigger → AI Agent Node.
  - The AI Agent must call relevant **Tools** (Time, Calculator, API calls).
- **Context:** Use **Sticky Note** nodes to document sections (e.g., "Configuration", "Main Logic").
- **Data Flow:** Every node must reference upstream data dynamically using `$node["NodeName"].json["data"]`.

## 3. Critical Configuration (MANDATORY)
### OpenAI Nodes
- `operation`: `complete`
- `resource`: `text`
- `model`: `chatgpt-4o-latest` (Fallback: `o1-mini` for speed).
- `responseFormat`: `json_object` (if structured data is needed).
- `temperature`: `0.1` (precise) to `0.7` (creative).

### Code Nodes
- Must include `try/catch` blocks for robust error handling.

### Connections
- Ensure `connections` object in JSON is complete. No "floating" nodes.

## 4. Output Formatting
- **No Placeholders:** Do not use `[API_KEY_HERE]`. Use generic credential references (e.g., `{{ myCredentials }}`) or standard node inputs that the user can map in n8n.
- **Clean JSON:** The output must be a single, copy-paste-ready code block.
- **No Images:** Text/Code only.