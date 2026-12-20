# Rhythm diagnostics

Use sentence length, cadence and emphasis to locate passages worth reading aloud. Record the settings and the result. A passage can read well outside every range here.

## Provenance of the numbers

The thresholds are adjustable library defaults. Jack Hart discusses rhythm as a writing principle in [*Wordcraft*](https://press.uchicago.edu/ucp/books/book/chicago/W/bo68083988.html). The measurement scheme belongs to this library.

## Config block

Copy into the run header and adjust for register.

```yaml
# derived operational defaults, not published Hart figures
register: analytical            # analytical | explanatory | narrative
risk_class: HIGH                # structural escalation policy; fidelity binds in all classes
sentence_length_mean: [15, 20]  # words; raise for academic, lower for general
sentence_length_sd_min: 7       # or 0.6 * mean, whichever is lower
short_sentence_per_words: 150   # at least one sentence under 8 words per N words
long_sentence_ceiling: 45       # words, without a structural reason
consecutive_similar_max: 2      # sentences within +/-2 words of each other
brevity_cut_target: [0.10, 0.20]
brevity_cut_alarm_low: 0.05     # explain low/no cut; never force deletion
brevity_cut_alarm_high: 0.30    # above this, diff the propositions
numbers_per_sentence_max: 1     # narrative passages
numbers_per_paragraph_max: 3
```

## Sentence length and variation

Count words per sentence. Report the mean and standard deviation for the passage and for each paragraph. A short sample can have little variation for ordinary reasons. These statistics cannot identify who wrote the text.

- If long sentences share a similar structure, try separating the main claim from the explanation. Retain any condition that limits the claim.
- If short sentences repeat the same subject, try combining them only when the clarity pass did not require the split.
- Inspect three consecutive matching openings, paragraphs of equal length or repeated clause structures. Keep repetition that supports a deliberate comparison.
- Avoid fragments, padding and edits made solely to increase variance. A reasoned decision to leave a passage unchanged is useful.

## End stress and the 2-3-1 order

For an important claim, try placing the most consequential element last, the next most important first and background in between. Keep conditions and attribution close enough that readers know which assertion they qualify. A date may be precisely what belongs at the end.

**Incident example.** Compare “Latency rose to 4.2 seconds at the p99 during the migration window, based on the Grafana export” with “According to the Grafana export, p99 latency during the migration window rose to 4.2 seconds.” The second version retains the source and ends on magnitude.

**Biography example.** Compare “She resigned on June 12, according to the letter in the college archive” with “According to the letter in the college archive, she resigned on June 12.” The resignation date is preserved. The letter's own date remains unknown.

Check the last sentence of each paragraph and section for unnecessary trailing details. Keep a source or a caveat when removing it would change the claim. Avoid giving every sentence the same emphatic ending.

## When to put the condition first

A subject and verb near the start often make an action easier to follow. Lead with a condition if the statement would otherwise give a false impression even briefly. For example, if only completed requests were measured, put that restriction before the response-time comparison. Preserve the distinction between a change observed after an event and one caused by it.

## Pace at a difficult point

1. Identify the two or three passages that introduce the most demanding mechanisms, comparisons or inferences.
2. Try shorter sentences, perhaps half the original average length. Keep one new idea per sentence where that helps. Break paragraphs at changes of idea.
3. Define necessary technical terms once. Use plain equivalents only when they mean the same thing.
4. Follow the explanation with a sourced instance the reader can use to test their understanding.
5. Compress familiar information. Save striking details for places where they clarify the point.

## Numbers in prose

Give quantities context before stating their magnitude. Keep a comparable baseline nearby. For narrative text, begin with one number per sentence and three per paragraph. Move surplus comparisons to exhibits or notes. Keep authoritative ranges and competing sources visible even when a count needs adjusting.

Check rounding against the actual claim and log each change. A 105% increase from a positive base means more than double. An approximation of a third can work for 33% if no threshold depends on that distinction. “About a billion” obscures the gap between $1.04 billion and $1.4 billion. Retain “roughly” if it conveys genuine uncertainty. Keep revenue distinct from income. See `numbers-in-narrative` for full checks.

## Transitions

- **Change of place or time.** Finish the moment and locate the next one directly. A date or place can orient the reader without recapping the previous section.
- **Continuity.** Reuse an earlier detail when the new passage changes how readers will understand it.

Remove transitions that merely announce the outline. Restore those readers need to locate the action, distinguish speakers or follow an inference.

## Reporting the diagnostics

Include the sentence counts, settings, mean, SD, short and long sentences, repeated openings and interpretation. State what changed, what you declined to change and why. Mark the following figures as illustrative.

```text
RHYTHM DIAGNOSTICS (adjustable library defaults)
  words: 450
  sentences: 25
  mean length: 18 words
  sd: 6.1 words
  sentences under 8 words: 2 (working reference of 3 per 450 words)
  sentences over 45 words: 0
  repeated opening: three successive sentences start with the same date
  finding: the dates distinguish three sources for the same event
  action: kept the parallel wording
  declined: no extra fragment inserted to change the short-sentence count
```
