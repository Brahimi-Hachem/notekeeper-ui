---
name: web-ui-design
description: >
  Guidance and a repeatable workflow for designing modern, usable web and GUI interfaces
  for webapps and websites. Use this skill when you want a consistent design process from
  discovery through handoff: research, wireframes, visual design, prototyping, accessibility,
  and developer-ready assets.
---

# Web UI / GUI Design Skill

Purpose
- Provide a compact, actionable workflow for designing polished, usable, and accessible
  web interfaces that are easy to implement and maintain.

When to use
- New feature UI design, redesign of an existing screen, building a dashboard or admin UI,
  or creating a small set of reusable UI components for a webapp.

High-level steps
1. Understand & scope
   - Goals: who, what, why, and success criteria.
   - Constraints: target devices, branding, performance, data privacy, internationalization.
2. Research & inspiration
   - Audit existing UI (take screenshots, note patterns and pain points).
   - Collect 3–6 inspirations and list what to emulate vs avoid.
3. Information architecture & flows
   - Map user journeys and the minimum screens required.
   - Identify states: empty, loading, error, success, edge cases.
4. Wireframes / low-fidelity prototypes
   - Quick grayscale sketches (paper or Figma) focusing on layout and hierarchy.
   - Validate flow and content order before styling.
5. Visual design
   - Define token set: colors, spacing, typography, radii, iconography scale.
   - Create 1–2 high-fidelity screens or a component library for reuse.
6. Interaction & accessibility
   - Define micro-interactions (hover, focus, loading states) and keyboard flows.
   - Run basic accessibility checks: contrast, semantic HTML roles, focus order.
7. Prototype & test
   - Usability quick test with 3–5 users or teammates; iterate on major findings.
8. Deliver to dev
   - Produce assets: redlines, token list, exported icons/SVGs, component variants.
   - Provide a short implementation checklist and sample markup/CSS or component props.
9. Iterate post-launch
   - Monitor analytics and qualitative feedback, then iterate.

Decision points and branching
- Mobile-first vs desktop-first: choose based on user behavior data; default to responsive
  mobile-first unless complex desktop interactions are required.
- Reuse vs custom: prefer existing design system/components unless the UX needs a unique pattern.
- Full redesign vs incremental: pick incremental for lower risk; full redesign if brand/tech
  constraints justify the effort.

Quality criteria (acceptance)
- Visual hierarchy is clear at 320px and 1440px.
- Primary actions are obvious and have at least 4.5:1 contrast ratio.
- Forms show clear validation and successful states.
- Keyboard navigation and focus states are present for interactive elements.
- Deliverables include tokens, example CSS/props, and exported assets.

Quick checklists
- Before handoff: tokens documented, icon SVGs optimized, responsive specs included.
- Before usability test: clear task scenarios, 3 prototype tasks, success metrics.

Example prompts (use these to invoke the skill)
- "Design a clean, mobile-first notes dashboard with create/edit/delete flows."
- "Provide high-level UI tokens and a sample header + card component for my Streamlit app."
- "Audit these screenshots and suggest quick visual improvements for clarity and spacing."

Suggested deliverables
- 2–3 wireframes (mobile and desktop), 2 high-fidelity screens, a token JSON (colors, fonts,
  spacing), and a short implementation guide with example HTML/CSS or component props.

How to iterate with this skill
1. Draft wireframes and attach to the ticket/PR.
2. Run a quick review with stakeholders; record decisions.
3. Update tokens and produce a single high-fidelity screen.
4. Hand off assets and provide a short QA checklist for devs.

Where to save outputs
- Save design files and exported assets in the project folder (e.g., `design/`), and link the
  token JSON into the repo (e.g., `design/tokens.json`). Keep the SKILL.md in
  `.agents/skills/web-ui-design/SKILL.md` for reuse.

Next actions for the user
- Tell me which screen or flow you want redesigned first (e.g., notes list, editor, auth).
- Or say "generate tokens + header + card" and I'll produce a starter token file and sample
  component markup/CSS you can drop into your app.
