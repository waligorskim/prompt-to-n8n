# n8n Best Practices and Knowledge Base

## Node Configuration
*   **Naming**: Give nodes descriptive names (e.g., "Transform Customer Data" instead of "Code").
*   **Versioning**: Always check for the latest version of a node in the n8n docs.

## Error Handling
*   Use **Error Trigger** nodes or "Continue On Fail" settings for critical steps.
*   Wrap complex code in `try...catch` blocks within the Code node.

## Expressions
*   Reference previous nodes: `{{ $node["NodeName"].json["propertyName"] }}`
*   Access incoming JSON: `{{ $json.propertyName }}`

*(This file to be expanded with user's specific cheatsheets)*
