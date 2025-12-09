# Validation Guide

Validation is key to ensuring your generated nodes and workflows are importable and functional in n8n.

## Tools
*   `validate_node_config`: Validate a single node object.
*   `validate_workflow`: Validate an entire workflow JSON.

## Validation Profiles

The MCP tools support different validation profiles to balance strictness vs. flexibility.

1.  **mininal**: Checks only basic structure (keys existence). Use for rough drafts.
2.  **runtime** (Default): Checks types, required fields, and basic logic.
3.  **strict**: Enforces all enum values, regex patterns, and deep constraints.
4.  **ai-friendly**: Lenient on minor formatting issues that AI often gets wrong, providing hints instead of errors.

## Auto-Sanitization
The validation system is active. It will attempt to fix:
*   **Type Coercion**: Converting `"true"` to `true`, `"100"` to `100`.
*   **Extra Fields**: Pruning fields not in the schema.
*   **Missing Defaults**: Injecting default values for missing required fields.

## Workflow
1.  **Draft**: specific node config.
2.  **Validate**: `validate_node_config(node={...}, profile="runtime")`.
3.  **Review**: Check `formatted_errors` or `fixed_config` in the output.
4.  **Refine**: Apply fixes provided by the tool.

## Common Validation Errors
*   `INVALID_NODE_TYPE`: The `nodeType` does not exist or matches `nodes-base.*` instead of `n8n-nodes-base.*`.
*   `MISSING_REQUIRED`: A field like `operation` or `resource` is missing.
*   `TYPE_MISMATCH`: Providing an array where a string is expected.

## Systematic Debugging Protocol

When encountering persistent validation failures or workflow errors, follow this protocol:

1.  **Isolate**: Test the failing node in isolation using `validate_node_config`. Do not debug the whole workflow at once.
2.  **Compare Profiles**: Run validation with `minimal` profile (to check basic structure) vs `strict` (to check deep constraints).
    *   If `minimal` passes but `strict` fails: It's a parameter format issue.
    *   If both fail: It's a structural/missing field issue.
3.  **Hypothesize**: Formulate a hypothesis (e.g., "The 'date' field requires ISO string, not timestamp").
4.  **Fix & Document**: Apply the fix. If it's a non-obvious schema requirement, note it for future reference.

