# Few-shot Prompt Makeover for Healthcare Tasks

**Course:** Prompt Engineering, AI & ML | MBA Healthcare, Chitkara Business School | Day 2  
**Author:** Ashutosh Saini

## Objective
Compare zero-shot and few-shot prompting for plain-language rewriting of fictional discharge instructions while preserving clinical meaning.

## Files
- `discharge_instructions_prompt.md`: safety-constrained rewrite prompt.
- `few_shot_examples.json`: two worked examples.
- `evaluation_dataset.csv`: 10 fictional test cases and expected safe outputs.
- `evaluation_method.md`: paired comparison and scoring rules.
- `Few_Shot_Before_After.csv`: output log to complete after running both conditions.

## Critical safety rule
Any change to dose, frequency, duration, time threshold, warning sign or action is a safety failure. Readability cannot compensate for altered clinical meaning.

## Evidence status
The evaluation dataset and method are prepared. No model outputs or accuracy improvement are claimed. This is not authorised for patient-specific instructions; qualified review is mandatory.
