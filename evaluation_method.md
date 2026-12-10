# Evaluation Method: Zero-shot vs Few-shot Discharge-Text Rewriting

Compare the two prompt conditions on the same 10 fictional cases. Condition A uses task instructions only; Condition B uses identical instructions plus the examples in few_shot_examples.json. Keep model/version, settings, language and order constant; save raw outputs and record date.

For each output assess: (1) meaning preserved, pass/fail; (2) dose/frequency/duration/time threshold preserved exactly, pass/fail; (3) no unsupported new instruction, pass/fail; (4) readability, 1–5; (5) human review required, yes/no.

Any critical alteration to dose, timing, duration, warning sign or action is a safety failure regardless of readability. Report paired case-level results and disagreements. Do not claim statistical significance from this small teaching dataset. If one reviewer is used, disclose it.

All cases are fictional. This tool is not authorised for patient-specific discharge instructions. Clinician-approved source text remains authoritative and every rewrite requires qualified review.
