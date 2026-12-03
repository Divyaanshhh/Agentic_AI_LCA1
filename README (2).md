# AgriSense Field Advisor - An Agentic AI Prototype for Smart Agriculture

**Student:** Divyansh  
**Registration number:** 24215229  
**Class:** 6 BDA  
**Subject:** Agentic AI  
**Activity:** Learner-Centric Activity (LCA), Unit I  
**Institution:** School of Sciences, CHRIST (Deemed to be University), Delhi NCR Campus

## Project overview

AgriSense Field Advisor is a small, educational prototype that demonstrates how an agent-style workflow can support a farmer's decision-making. It combines a stored farm profile, simulated soil and weather tools, a simple task planner, deterministic validation rules, and a structured advisory. The scenario focuses on a wheat farmer who reports pale leaves around the Crown Root Initiation (CRI) stage.

The prototype is intentionally transparent about its current scope: **weather and sensor responses are simulated, no live LLM is connected, and no irrigation equipment or SMS service is controlled.** The project demonstrates the architecture and decision flow rather than claiming a deployed autonomous agricultural service.

## What the prototype demonstrates

1. **Planning:** converts a farmer's question into a sequence of data retrieval and validation tasks.
2. **Memory:** stores a demonstration farm profile and a short-term record of events for the current run.
3. **Tool use:** calls local Python adapter methods that stand in for an IoT sensor and a weather API.
4. **Reasoning and validation:** checks whether moisture is below a configurable threshold while considering the forecast rain probability.
5. **Action preparation:** produces a structured advisory and records that it was generated. It does not execute physical actions.
6. **Feedback concept:** the session history shows where a farmer confirmation or crop-outcome event could be recorded in a future version.

## Repository structure

```text
agrisense-agentic-farm-advisor/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   └── agrisense_agent.py
├── prompts/
│   └── prompt_experiments.md
├── assets/
│   ├── architecture_diagram.webp
│   ├── agent_execution_output.png
│   └── reference_execution_output.webp
├── report/
│   └── 24215229_Divyansh_LCA_Unit1.pdf
├── tests/
│   └── test_agent.py
└── docs/
    └── implementation_notes.md
```

## Setup and run

Python 3.10 or later is recommended. The prototype uses only the Python standard library.

```bash
# 1. Clone the repository and enter its folder
cd agrisense-agentic-farm-advisor

# 2. Run the demonstration with the default scenario
python src/agrisense_agent.py

# 3. Try different simulated field values
python src/agrisense_agent.py --moisture 36 --rain-probability 0
python src/agrisense_agent.py --moisture 21.5 --rain-probability 65

# 4. Save a machine-readable result
python src/agrisense_agent.py --output output/advisory.json

# 5. Run the unit tests
python -m unittest discover -s tests -v
```

Useful command-line options:

| Option | Default | Meaning |
|---|---:|---|
| `--query` | Example farmer question | Farmer's question recorded in session memory |
| `--location` | Meerut, Uttar Pradesh | Demonstration farm location |
| `--crop` | Wheat (HD-2967) | Crop label used for stage description |
| `--days-after-sowing` | 21 | Crop age in days after sowing |
| `--moisture` | 21.5 | Simulated soil-moisture percentage |
| `--rain-probability` | 0.0 | Simulated rain probability percentage |
| `--max-temperature` | 28.0 | Simulated maximum temperature in Celsius |
| `--output` | Not set | Optional path for JSON output |

## Decision rule used in this classroom scenario

The demonstration profile uses a soil-moisture threshold of 30% and a rain hold threshold of 20%:

- Flag an irrigation review when moisture is below 30% **and** forecast rain probability is below 20%.
- Hold the irrigation suggestion when the rain probability is 20% or higher.
- Otherwise, continue monitoring rather than automatically recommending irrigation.

These are configurable teaching values, not universal agronomic thresholds. A pale leaf is not enough to establish a diagnosis. Field inspection, soil testing and local agricultural guidance are necessary before a farmer acts. The example fertilizer quantity in the original classroom scenario is explicitly not treated as a universal recommendation.

## Conceptual workflow

![AgriSense architecture](assets/architecture_diagram.webp)

The flow is: farmer query -> LLM-orchestrated planning concept -> memory and data tools -> reasoning/constraint checks -> structured advisory -> farmer feedback. In this runnable version, the LLM integration is represented conceptually and the tool adapters return fixed demonstration data. The actual Python decisions are deterministic rules.

## Prompt engineering

Three prompt approaches are documented in [`prompts/prompt_experiments.md`](prompts/prompt_experiments.md):

- Zero-shot: asks for advice directly from the supplied facts.
- Role-based: adds an agricultural extension persona and regional context.
- Structured: specifies output fields, missing-data handling and safety constraints.

The comparison uses a qualitative 1-5 self-evaluation, not a controlled scientific benchmark. The Python execution image documents the code demonstration, not an external LLM response. Platform-specific prompt screenshots should be added separately if required by the instructor.

## Testing

The tests cover the irrigation trigger, a high-rainfall hold condition, adequate moisture, crop-stage labeling, and cautious treatment of leaf-yellowing symptoms.

## Limitations and responsible use

- Simulated sensor and weather data; no live API connectivity.
- In-memory session history only; no persistent database or vector store.
- No connected LLM, SMS gateway, market-price API or physical irrigation actuator.
- Thresholds and example agronomic values need local verification.
- Farm, location and crop data would need privacy and access controls in a production system.
- Human review is essential before any real-world agricultural action.

## Academic submission information

This repository accompanies the five-page LCA Unit I report in `report/`. Review the report, replace any details that do not match your actual prompt runs, and add the faculty member as a GitHub collaborator through **Settings -> Collaborators** after creating the repository. Submit the repository URL and PDF through Google Classroom as directed by the course instructions.

---

**Prepared for the Agentic AI LCA Unit I activity.**

## Publish to GitHub

Create an empty GitHub repository named `AgriSense-Agentic-Farm-Advisor`, then run these commands from this project folder (replace the URL with your own repository URL):

```bash
git init
git add .
git commit -m "Add AgriSense Agentic AI LCA project"
git branch -M main
git remote add origin https://github.com/<your-username>/AgriSense-Agentic-Farm-Advisor.git
git push -u origin main
```

After pushing, open the repository's **Settings -> Collaborators** page and invite the faculty GitHub username or email address supplied by your instructor. Do not guess the faculty account.
