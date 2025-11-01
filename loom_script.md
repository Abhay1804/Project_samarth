# Loom 2-minute script & storyboard for Project Samarth
Use this exact script when recording your 2-minute Loom video. Follow the timestamps.

0:00–0:10 — Title slide / intro
- Show name, project title “Samarth — Agriculture + Climate Q&A” and the goal line.
- Script: "Hi — I’m [Your Name]. This is Project Samarth — a Q&A prototype that reasons across agriculture and climate datasets."

0:10–0:40 — Data & sources (show browser pages)
- Show data.gov.in dataset page and IMD API doc (or mention them).
- Script: "I programmatically ingest datasets from data.gov.in (Ministry of Agriculture) and IMD. The system normalizes names and units and stores them in a small analytics DB so numeric SQL aggregates are precise and LLM-based synthesis provides natural language answers."

0:40–1:20 — Demo
- Switch to the app UI.
- Type: "Compare average annual rainfall in Maharashtra and Karnataka for the last 3 years and list top 3 crops by volume." Click Ask.
- Script while demo runs: explain outputs and show source links in the UI.

1:20–1:50 — Architecture & design choices
- Show a simple diagram or point to README.
- Script: "Ingest -> Normalize -> Index/Retrieve -> LLM synth. Numeric claims come from SQL; textual reasoning comes from RAG/LLM."

1:50–2:00 — Close
- Script: "Repo and run instructions are in the README. Thank you!"
