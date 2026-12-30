# How We Work: Verification, Counted Numbers, and Clarifying at the Intake

This is the working method behind the skills in this repository. It was not designed on a whiteboard. Each principle below was paid for by a specific failure: a conclusion that sounded finished and was not, a number that looked exact and had never been counted, rework that began at intake because we had not clarified the requirements before work began.

Three principles carry the whole method. The verifier is not the producer. Every number used as evidence must have been counted by someone. And the cheapest hour in any process is the hour spent clarifying at the intake, before the work starts. The skills in this repository are these three principles made executable; this document is why they are shaped the way they are.

## 1. The verifier is not the producer: change the person, and ideally the evidence path

When the producer says "done," that is a lead, not evidence. The producer may be the person who wrote the code, the person who wrote the report, or the AI agent that generated the result. Whether the result actually holds has to be checked against the original sources. The question is who does the checking.

The easiest substitution to slip past a reader is self-checking dressed up as independent verification. The executor finishes the work, then reopens the files, reruns the tests, and rechecks the original sources. That is responsible self-checking, and it catches a great many errors. But the executor is still the same person, working with the same assumptions, habits, and blind spots. A passed self-check may be written as "self-check passed" — never as "independently verified." Independent verification requires someone — person or agent — who took no part in producing the result.

In one defect closure, the ticket was marked closed with no explanation. The executor searched the code repository, saw that an unmerged fix branch still existed, and concluded the fix had never reached the main line — the ticket had been closed without a fix. The independent reviewer did not follow the branch. The reviewer checked the merge records instead: the fix had been formally merged into the main line weeks earlier, and later versions had already moved past it. The other branch was an alternate implementation of the same fix; that it was never merged was normal. What the ticket was actually missing was a closing note, not the fix.

The two sides were checking two different things. The executor asked, "Is it still sitting there in to-do form?" The reviewer asked, "Did it enter the formal record?" The miss was not due to carelessness. The executor followed the path their own assumptions had laid out, and that path happened not to answer the question. The first value of independent verification is a different person — and, ideally, a different evidence path. The producer looks at their own work one way; somebody else does not start from there.

Independence has a cost. It takes another person, or another agent who had no part in the production, plus extra time, and it can slow delivery. Spread it over every small action and the process becomes too heavy to move — it either stalls or degenerates into ceremony. So: self-check every time; independent verification by risk. Outward deliveries, irreversible actions, anything touching money or permissions, and results that would change an important conclusion are worth a second pair of eyes that did not produce them. A low-risk, reversible change may ship on self-check evidence — but the evidence level must be stated honestly. A self-check is a self-check. Where independent verification was not done, say so: that part remains *unverified*, and a self-check is not allowed to stand in for it.

Independent verification is not distrust of the executor. It is the discipline of keeping "I am confident in my own work" and "someone else has checked it" apart. Both kinds of confidence are worth something. They are not allowed to share one word.

## 2. Every number used as evidence must have been counted by someone: an echo is not a record, and only a match against the original records counts

Numbers in a report look like the most factual things on the page: precise digits, units, decimal points. But a number carries no provenance by itself. Until it says who counted it, and where, it cannot be used as evidence. People and AI agents alike are capable of writing an estimate, a cached figure, or a range read off a summary card as if it were an exact count.

In one outward submission, the completion page echoed everything back correctly — title, price, all of it. The executor reported "submitted" on the strength of the echo, and downstream work proceeded on that basis. Later, someone searched the independent list item by item. There was no such record. The difference was not a rounding error; it was the existence of an entire record. The echo said it was there; the original record said zero.

The correct way to count that case was to leave the echo. First, match the independent list item by item — title, ID, price. Second, check the credit balance before and after the action: no credit had been deducted, which meant the action had never actually happened. Only when both places agree has the number been counted. The check downgraded that conclusion from "submitted" to "unverified," and the checking rule changed permanently: on a second read-back, accept only the independent list. If it is not found there, the entry reads "no such record — unverified." A completion page's echo is never accepted as proof.

The same kind of error occurred once more later. Tracing it down, the cause was not that someone had forgotten the lesson. The checking instruction itself still said "check the submission text," which led the executor straight back to the untrustworthy echo. Once the instruction was changed, that class of check stabilised. Fixing an error properly means changing not only the conclusion it produced this time, but the rule that routed everyone toward the bad evidence.

Numbers that can serve as evidence usually have a few traits in common. They come from original records that can be checked item by item — not from a second-hand echo, an overview card, or someone else's summary. They make clear who counted, where, and when; for quantities that change, they state which point in time was counted. When a state changes, count before and after, look at the difference, and check it against the actual consequences — is the record there, was the credit deducted, did the test really run. When two sources disagree, do not pick the one you prefer: mark it unverified first and find out why they differ.

Counting is slow, and going back to the original records is slower. Writing "unverified" when you cannot produce a count does not look good either. But a wrong number enters the next stage wearing the name of fact, and everyone downstream keeps working from a result that does not exist; correcting that usually costs far more than counting once, properly. Estimates may stay in plans, labelled as estimates. They may not serve as acceptance conclusions. Acceptance admits only counted numbers. Anything not counted is written down, honestly, as unverified.

And if a number will decide an outward conclusion, the producer should ideally not be the only one to count it. If you did the count yourself, say so. Have someone else count it again, by a different path, and that is the independent verification of the previous section. The two principles meet here: a number needs a provenance, and whether that provenance survives somebody else recounting it is the same question seen from two sides.

## 3. Clarify at the intake, before the work starts: spend the cheapest time to avoid the costliest rework

We come from full-stack engineering. We held hardware and full-stack roles at large platform companies before going independent. Reviewing our own weak point, we located it not in execution and not in acceptance, but at the intake: requirements were not clarified and written down before work began, and most rework traced back to intake. Of the three stages, the intake is the lesson we set out to teach ourselves. It is not a slogan.

The faster the tools get, the cheaper execution becomes — and the more expensive a wrong direction is. An unclarified constraint travels with the code, the documents, and the reports all the way down, and the later it surfaces, the more it costs to change. The time spent at the intake is the cheapest time in the whole process.

Clarifying does not mean asking about everything. Before asking, check the facts you can check yourself: files, records, live status. What you find, you do not need to ask about. What you cannot find, mark unverified. What remains for the decision-maker is only what is genuinely theirs to decide. Nor does clarifying mean confirming without end. This workflow runs on two tracks, divided by reversibility and outward impact.

- **Heavy track.** Irreversible work, outward deliveries, anything spending money, touching permissions, or resting on contradictory definitions goes heavy. Heavy work runs the full process: the clarification is written as five points — goal, scope, not-doing list, acceptance criteria, open items. Large jobs are sliced first, and the decision-maker reviews the slice list before work starts. Work begins when every open item that needs the decision-maker's call has been cleared.
- **Light track.** Low-risk, reversible work within one's authority runs light. It takes three lines in the conversation — goal, acceptance criteria, default assumptions — and then proceeds. The default assumptions are written down together with their rollback, so they can be adjusted at delivery instead of blocking the start. If new risk appears on the light track, the job returns to the heavy track at once.

Two companion rules keep clarifying from becoming a bottleneck:

- Ask everything a round needs in one pass — no squeezing out questions one at a time, no chains of follow-ups. If a genuinely new fact later emerges that would change an earlier assumption, it may be raised once, with evidence, marked as new information. Old questions are not re-asked.
- Agreements are filed, and the filed version governs afterwards. If the filing channel fails, a timestamped conversation may serve as the temporary basis, marked "agreed in conversation, not yet filed / unverified," and is backfilled once the channel recovers.

Clarifying has its own cost: time, patience, and — past a point — turning every small decision into an interruption of the decision-maker until execution suffocates. The two tracks and these two companion rules put a ceiling on that cost. Clarify at the intake is not about making execution slower. It is about moving rework from the most expensive place in the process to the cheapest.

In its structure, this workflow drew on public methodology repositories — skill collections, plugin collections, that kind. What we borrowed was the way the methods are organised. No text was copied, and the parameters and thresholds were set anew from our own actual cases.

## Closing: what this method costs, and what it buys

None of this is free. Independent verification takes a second person, or a second agent that took no part in producing the result. Counting from original records is slower than reading a summary. Clarifying at the intake delays the visible start of work, and writing "unverified" where a count cannot be produced does not look good on a report.

What it buys is that conclusions mean what they say. "Verified" means someone who did not produce the result checked it, ideally by a different path. A number used as evidence means somebody counted it from the original records, somewhere, at a stated time. "Unverified" is not an embarrassment to hide; it is the honest label that keeps the next stage from building on a result that does not exist.

We do not apply the full weight of this method to everything. Low-risk, reversible work moves on the light track, on self-check evidence, with its evidence level stated plainly. The discipline is not about weight. The discipline is never letting a lighter level of evidence borrow the name of a heavier one.
