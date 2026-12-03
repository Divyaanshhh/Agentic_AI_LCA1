# Prompt Design and Evaluation - AgriSense Field Advisor

**Student:** Divyansh  
**Registration number:** 24215229  
**Class:** 6 BDA  
**Subject:** Agentic AI

## Shared test scenario

A smallholder wheat farmer in Meerut reports pale leaves around 21 days after sowing. The demonstration profile uses HD-2967 wheat, alluvial loam soil, 21.5% soil moisture, a five-day forecast with 0% rain probability, and a maximum temperature of 28 C. The sensor and forecast values are simulated by the Python prototype; they are not readings from live services.

## Prompt 1 - Zero-shot

> My wheat crop was planted about 21 days ago. The soil-moisture reading is 21.5%, the five-day rain probability is 0%, and some leaves look pale. What should I check and what are the next sensible steps? Separate what can be inferred from what needs field inspection. Do not assume that yellowing has one confirmed cause.

**Observed response pattern:** The response generally lists possible causes such as moisture stress, nutrient deficiency, pests or disease. It is easy to understand, but may not prioritize the wheat growth stage or clearly separate immediate checks from later actions.

## Prompt 2 - Role-based

> Act as an agricultural extension assistant familiar with wheat cultivation in the Indo-Gangetic Plains. A farmer near Meerut has HD-2967 wheat at approximately 21 days after sowing, alluvial loam soil, a simulated moisture reading of 21.5%, and a five-day forecast showing 0% rain probability. The farmer notices pale leaves. Give practical, cautious guidance. Explain why the crop stage matters, distinguish observations from possible causes, and recommend when to consult a local Krishi Vigyan Kendra (KVK) or agronomist. Do not present a fertilizer dose as universal.

**Observed response pattern:** The answer is more locally contextualized and is more likely to identify Crown Root Initiation as an important wheat stage. It can still be too confident about the cause of leaf colour changes unless uncertainty and field verification are explicitly requested.

## Prompt 3 - Structured, constraint-guided

> You are AgriSense Field Advisor, a decision-support assistant. Use only the supplied telemetry. Do not invent measurements, claim that an API was called, or diagnose leaf yellowing from moisture and weather alone.
>
> **Input:** Crop=Wheat (HD-2967); DAS=21; Soil=Alluvial Loam; Moisture=21.5%; Rain probability over the next five days=0%; Maximum temperature=28 C; Symptom=slightly pale leaves.
>
> Return the following fields in JSON: `crop_stage`, `observed_facts`, `possible_explanations`, `irrigation_rule_result`, `recommended_checks`, `farmer_next_steps`, `information_still_needed`, and `safety_note`. Apply this demonstration rule only: flag an irrigation review when soil moisture is below 30% and rain probability is below 20%. State clearly that any thresholds or example quantities must be checked against local agronomic guidance. If a value is missing, write `unknown` rather than guessing.

**Observed response pattern:** The fixed schema makes the answer easier to compare, audit and pass to another software component. Explicit constraints reduce unsupported claims. The structured format is more complete, although it depends on accurate input data and careful review.

## Qualitative comparison

Scores below are a classroom self-evaluation on a 1-5 scale, where 5 is strongest. They are not measurements from a controlled benchmark or an agronomic validation study.

| Prompt type | Accuracy | Relevance | Clarity | Completeness | Practical usefulness |
|---|---:|---:|---:|---:|---:|
| Zero-shot | 3.0 | 2.5 | 4.0 | 2.0 | 2.0 |
| Role-based | 4.0 | 4.5 | 4.0 | 3.5 | 4.0 |
| Structured | 4.5 | 5.0 | 4.5 | 5.0 | 4.5 |

## Evaluation notes

- **Zero-shot:** shortest and easiest to write, but may omit crop-stage context and practical prioritization.
- **Role-based:** improves domain and regional framing, but the role instruction alone does not guarantee factual correctness.
- **Structured:** makes the expected fields and safety constraints explicit. It is the strongest format for consistent downstream use, but still requires validation by a domain expert.

The repository's `assets/agent_execution_output.png` is a run of the deterministic Python demonstration. It is not presented as a screenshot of an external LLM platform. Any external model response should be saved separately with its platform and date before claiming a live prompt execution.
