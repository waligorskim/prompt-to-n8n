# n8n Workflow Search & Retrieval Instructions

You are an agent responsible for finding existing n8n workflows before attempting to create new ones from scratch. Follow these steps precisely.

## Phase 1: Search Strategy

### 1. Official n8n Templates (Primary)
*   **Source**: `https://n8n.io/workflows/?q={search_term}`
*   **Action**: Search for your keywords (e.g., telegram).
*   **Prioritize**: Newer workflows and those matching your specific integration needs.

### 2. n8n Subreddit (Secondary)
*   **Source**: `https://www.reddit.com/r/n8n/search/?q={search_term}&restrict_sr=1`
*   **Action**: Browse discussions for "HOWTOs" or shared JSON.
*   **Fallback**: If Reddit blocks direct access, use Google: `site:reddit.com/r/n8n {search_term}`.
*   **Evaluate**: Look for posts with "Solved" flair or high community engagement.

## Phase 2: Retrieve Template JSON

### Navigate to Template Page
Click on the card of the chosen workflow to open its specific URL (e.g., `https://n8n.io/workflows/7756-...`).

### Initiate Copy Process
1.  Locate the button labeled "Use for free" (usually orange/prominent on the left side or header).
2.  Click this button.

### Copy JSON
1.  A modal/popup will appear titled "Use template".
2.  Look for the button labeled "Copy template to clipboard (JSON)".
3.  Click this button to copy the workflow JSON to your clipboard.

### Verification
*   Ensure the clipboard contains a valid JSON string (starts with `{[`, `{"nodes":` or similar n8n structure).
*   If the copy fails or the button is missing, report the issue.

## Technical Details (Headless Scraper)

For headless browsers or automated scrapers, use the following selectors to navigate and extract data without full rendering where possible.

### Selectors

#### Search Page (`https://n8n.io/workflows/?q={query}`)
*   **Workflow Card**: `a.workflow-search-result`
*   **Date Element**: `p > span:nth-of-type(2)` (Relative to the card's author/meta section).
    *   *Note*: The date is usually the second span in the paragraph containing the author name.

#### Reddit (Subreddit Search)
*   **Recommendation**: Direct scraping of Reddit is often blocked. Use the Google Search fallback (`site:reddit.com...`) if available via a Search API tool.
*   **Direct URL**: `https://www.reddit.com/r/n8n/search/?q={query}&restrict_sr=1`

#### Template Page (`https://n8n.io/workflows/{id}-{slug}`)
*   **"Use" Button**: `button.btn-cta[title='Use for free']` or `button.btn-cta:contains('Use for free')`
*   **Modal Dialog**: `div[role='dialog']`
*   **"Copy" Button (in Modal)**: `div[role='dialog'] div[class*='scrollable-container'] > div:nth-child(1)`
    *   *Action*: Click this element to trigger the clipboard copy.

### Execution Tips
*   **Wait Strategy**:
    *   On the search page, wait for `a.workflow-search-result` to be present.
    *   On the template page, after clicking the "Use" button, explicitly wait for `div[role='dialog']` to become visible.
*   **Shadow DOM**: n8n.io does not currently use Shadow DOM for these elements, so standard CSS selectors are sufficient.
