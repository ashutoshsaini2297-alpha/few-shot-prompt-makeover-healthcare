# Plain-language discharge instruction rewriting prompt

Rewrite the supplied fictional discharge instruction so a Class 6 student can understand it. Preserve all clinical meaning, medicine names, doses, timing and warning signs exactly as supplied. Do not invent or simplify dosage instructions. If anything is unclear, flag it for clinician review. Provide English and Hindi versions. State that the original clinician-approved instruction takes precedence.

## Few-shot example 1
Input: "Return for review as advised by the treating clinician."
Output: "Please come back for your follow-up visit on the date your doctor gave you."

## Few-shot example 2
Input: "Seek urgent medical attention if symptoms worsen."
Output: "If you start feeling worse, get medical help urgently."

## Safety
This is a readability aid, not a substitute for clinician review. Never alter medication dose, frequency or duration.
