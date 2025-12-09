# Standard Operating Procedure: n8n Workflow Search

## Phase 1: Search Strategy

### 1. Official n8n Templates (Primary)
- **Source:** `https://n8n.io/workflows/?q={search_term}`
- **Action:** Search for keywords matching the integration (e.g., "telegram", "google sheets").
- **Prioritize:** Newer workflows and those matching specific integration needs.

### 2. n8n Subreddit (Secondary)
- **Source:** `https://www.reddit.com/r/n8n/search/?q={search_term}&restrict_sr=1`
- **Action:** Browse for "HOWTOs" or shared JSON logic.
- **Fallback:** If direct access fails, use Google Search: `site:reddit.com/r/n8n {search_term}`.
- **Evaluate:** Look for "Solved" flair or high engagement.

## Phase 2: Template Retrieval & JSON Extraction

### Navigation
1. Open specific workflow URL (e.g., `https://n8n.io/workflows/7756-...`).
2. Locate the **"Use for free"** button (orange/prominent).

### Extraction Logic (Headless/Automated)
If extracting via script/tool, use these selectors:
- **Workflow Card:** `a.workflow-search-result`
- **Date Element:** `p > span:nth-of-type(2)` (relative to author section).
- **"Use" Button:** `button.btn-cta[title='Use for free']`
- **Modal Dialog:** `div[role='dialog']`
- **Copy JSON Button:** `div[role='dialog'] div[class*='scrollable-container'] > div:nth-child(1)`

### Verification
- Ensure the clipboard/output contains a valid JSON string starting with `[` or `{"nodes":`.
- If copy fails, report issue immediately.