# Auto PPT Generator — Write-up (≈250 words)

This app demonstrates how long-form text can be automatically mapped into a styled PowerPoint presentation using an LLM and the `python-pptx` library.

When the user pastes text and optionally provides guidance (such as “make this an investor pitch”), the app sends both to a chosen LLM (via the user’s API key). The system prompt instructs the LLM to output JSON representing slides, where each slide has a title and bullet list. This JSON is parsed and used to generate slides dynamically.

If the user uploads a PowerPoint template (`.pptx` or `.potx`), the app loads it as a base using `python-pptx`. New slides are appended using the template’s existing layouts (title, content, etc.), so fonts, colors, and background styles are preserved. Placeholder images from the template remain intact, ensuring consistent branding and visual design. If no template is provided, a default blank presentation is created.

The generated `.pptx` is saved and returned to the user for download. API keys are never stored or logged—only used in-memory for the request. This ensures privacy and security.

This design balances flexibility with simplicity: the LLM performs semantic chunking of text into slides, while `python-pptx` enforces a structured, styled output. The result is a presentation that reflects both the content of the input text and the visual identity of the uploaded template.

The app can be extended with speaker notes, stylistic presets, or slide previews, but even in its minimal form it fulfills the requirements: smart text-to-slides mapping, template style application, and downloadable results, all in a browser-friendly, open-source package.
