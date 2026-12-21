---
name: audit-website
description: Audit a website or web application for performance, accessibility, SEO,
  technical quality, safe security hygiene and broken links. Use for launch readiness
  and iterative fix verification. Prefer a bounded read-only audit of an authorized
  site, with available browser checks or an already configured squirrelscan tool.
---

# Audit website (portable edition)

Based on squirrelscan's Audit Website workflow. This personal skill runs with available tools. It does not install the squirrelscan CLI or connect its MCP service automatically.

## Scope and baseline

Identify the target URL or project and audit permission. For a public third-party site, limit review to ordinary public pages and passive observations. For a user-controlled site, agree on scope, representative routes, and depth. Do not bypass restrictions, submit forms, trigger state-changing requests, or perform intrusive tests. Protect sessions, authentication headers and private content.

First prefer a small representative sample, then expand within authorized rate and scope. Do not treat a blocked, redirected out-of-scope or unreachable page as audited. Where possible compare equivalent routes and conditions before and after changes.

## Tool selection

- Use an already configured, trusted browser, existing project checks, Lighthouse or accessibility tooling if available. Do not download or execute an installer on the user's behalf as part of the normal audit.
- If the squirrel CLI is already present and approved for the project, check its version and use verified current documentation for a bounded, passive/local audit. Start with the documented quick level, offline mode where supported, and keep the report private. Do not report its score unless its actual report is available.
- If squirrelscan MCP is already connected, verify scope, privacy and costs using its current official tool documentation. Do not start paid scans, publish reports, schedule recurring scans, add sites to a dashboard, or transfer private data without explicit authorization for those consequences. Do not assume a tool is connected.
- If no scanner is available, perform a manual evidence-based review with the browser and source inspection. Clearly label it a manual sample, not a squirrelscan report; only use tools that exist in the current environment.

## Review dimensions

1. Accessibility: semantic landmarks/headings, accessible names, navigation and visible focus, contrast, text alternatives, keyboard flow, reduced-motion behavior.
2. Performance: image delivery, loading behavior, fonts, large bundles, layout shifts and costly animation. Use measured data where possible; distinguish lab from field data and unknown metrics.
3. SEO and content: accurate titles/descriptions, crawl/index intent, canonical URLs, internal links, meaningful headings, public structured data and useful page content.
4. Technical: broken public links, rendering errors, responsive layout, status/redirect behavior, expected canonical domain, console errors.
5. Security hygiene: review visible HTTPS and headers, safe handling of sensitive data and configuration in authorized source, and known dependency review outputs. Do not perform invasive probing.

For each finding record route, observed evidence, impact, confidence, affected source if known and a practical fix. Confirm whether unusual behavior is intentional (login, noindex, robots rules, 404). Do not treat skipped checks as passes, and separate automated results from human judgment.

## Fix and verify

Prioritize blockers, then high-impact defects, then lower-impact polish. Map issues to source and offer a batch of targeted fixes. Edit or deploy only within the user's existing authorization; do not remove intentional security/privacy constraints solely to improve a score. Run existing project checks and repeat comparable audit steps when changes are made. Show before/after results and remaining gaps. Do not invent a numerical health score or promise total coverage.

Sources: https://github.com/squirrelscan/skills/tree/main/skills/audit-website and https://docs.squirrelscan.com/ (MIT). Modified into an independent audit workflow with optional, preconfigured scanner support. See LICENSE.
