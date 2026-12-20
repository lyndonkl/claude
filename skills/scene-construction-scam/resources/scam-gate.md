# Worked SCAM assessments

[Vince Filak discusses SCAM in *Dynamics of Writing*](https://dynamicsofwriting.com/2024/05/08/filak-furlough-tour-update-hanging-out-with-wichita-state-university-and-the-sunflower-staff/). Record Setting, Character, Action and Meaning in a table with each slot's content and the external evidence supporting it.

Evaluate these checks in order.

1. **Completeness.** Are all four slots supported?
2. **Meaning.** Does the interpretation stay within what the other slots establish?
3. **Alternatives.** Would a skeptical reader draw that inference?
4. **Specificity.** Hide the source column. Could someone with only the topic and period have written this from common knowledge? If so, reject the candidate. A generic description of a data center is easy to supply. A particular routing error at 03:12 requires a record.

Record each result and the final disposition. The abbreviated examples below use hypothetical records to demonstrate decisions. Their identifiers are for practice only. Production requires actual source pointers and a complete ledger.

## 1. Engineering incident · pass

| Slot | Content | Illustrative evidence |
|---|---|---|
| S | April 12, US-East control plane, deployment freeze lifted and third cell active | Change calendar CH-8841 and cell status log |
| C | API error rate rose from 0.02% at 09:41 to 31% at 09:47. The process exited on a configuration error. | Error panel export and crash report |
| A | Configuration merged at 09:44, reached the third cell at 09:46, parser rejected the key and exited at 09:47:11 | Commit 7f2a9c1, rollout log lines 118–140, node 31 trace |
| M | The third cell received the key before the parser rejected it. | Rollout log and trace |

The records establish the sequence. They do not establish that the freeze was the only safeguard.

## 2. Market history · pass

| Slot | Content | Illustrative evidence |
|---|---|---|
| S | May 15, Treasury auction venue, 10-year issue, 13:00 deadline | Auction notice, page 1 |
| C | Dealers received 34.1% versus a 12-month average of 17.8%. The issue cleared above the prior market yield. | Results and comparison series, tables 1 and 3 |
| A | Bidding closed, allocation was announced, market yield then moved four basis points | Closing notice, results release, dated transaction file |
| M | Dealers took a larger share than their recent average. | Tables 1 and 3 |

The records support a comparison of allocations. They cannot identify what dealers believed.

## 3. Terminal operations · pass

| Slot | Content | Illustrative evidence |
|---|---|---|
| S | May 14, terminal berth 6, single-shift gate hours and 94% yard utilization | Berth log 2214, gate notice 21-14 and yard report |
| C | The terminal was near its measured storage capacity and operated one gate shift. | Yard report and gate notice |
| A | Vessel logged at 06:12, unloading began at 19:40, first container cleared the next morning | Berth log 2214 and May 15 gate transaction |
| M | The vessel waited more than thirteen hours before unloading began. | Two times in berth log 2214 |

The interval is documented. Attributing the wait to staff shortages requires more evidence.

## 4. Biography · fail

A June 3 letter refers to ignoring a memo in March. The proposed scene adds a crowded office, late sunlight, an exacting disposition and a belief that the department would oppose the writer. The record supplies none of these and includes no three-event sequence. Gates 1 and 4 fail. Summarize only what the letter documents. Ask whether any dated account of the meeting survives.

## 5. Model evaluation · revise and reassess

The run manifest and training logs show a scheduled restart at step 118,000, loss decreasing from 2.31 to 2.09 over the next 3,000 steps and gradient spikes ceasing. A proposed interpretation blames the optimizer and describes two weeks spent investigating the data. Gate 2 fails. Keep the observed sequence. Require separate records for the investigation and a comparison that could distinguish causes. Recheck the setting, system state and all four gates before using this as a scene.

## Failed candidates

Use supported summary by default. When helpful, return a specific reporting question, describe a documented absence or cut the passage. Never keep unsupported scene text pending review. A source pointer records where a claim came from. Its accuracy remains a separate question.
