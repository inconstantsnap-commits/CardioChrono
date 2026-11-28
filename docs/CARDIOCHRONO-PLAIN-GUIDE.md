# CardioChrono, Explained Plainly

*A dummy's guide to what we're building, why it matters, and how it works — written for the project lead first and the NIH judges second. If any sentence in here needs a dictionary, that sentence is wrong.*

---

## 1. The problem: the chart that accidentally lies

Imagine a heart patient, Mrs. Alvarez.

- In **January**, a scan shows her heart pumping weakly. Her doctors treat her for serious heart failure.
- In **April**, a new scan is taken. The result sits in a queue and nobody sees it yet.
- In **June**, the April scan is finally read: her heart has improved a lot. Her treatment plan changes.

Now it's June, and a researcher asks a simple question: **"Back in January, what did we know about Mrs. Alvarez?"**

An ordinary medical database answers with *everything it knows today* — including the April scan. So it says, in effect, "in January we already knew her heart would improve." **That's a lie, and nobody told it on purpose.** The database simply has no sense of *when each fact was learned*. It mixes up "what is true" with "what we knew at the time."

That mistake has a name in our project: **future-information leakage** — tomorrow's knowledge leaking into yesterday's question. It quietly corrupts research, because a system that secretly peeks at the future looks smarter than it really is, and its "discoveries" can't be trusted or reproduced.

**CardioChrono exists to build a database that cannot cheat this way.**

## 2. What we're building, in one sentence

A medical knowledge system where **every fact carries its dates and its evidence**, so it can answer questions *as of any date in the past*, using only what was actually known by that date — and show its working.

## 3. Every fact is a sticky note

Forget databases for a moment. Picture every fact as a **sticky note** on a patient's chart. Each note says:

- **What** is being claimed ("her heart pumping strength was measured at 32%")
- **Who** says so, and **what evidence** they point to ("Dr. Lee's scan report, page 2")
- **When it happened** (the scan date)
- **When we found out** (the date the report was released — not always the same day!)
- **How sure we are** — including, sometimes, "we honestly don't know"

Two rules make the whole system work:

1. **Notes are never erased.** If a later report corrects an earlier one, we stick a *new* note on top that says "this replaces that one." The old note stays underneath. Anyone can peel back the layers and see exactly what was believed at every point in the past.
2. **A note can't be used before it existed.** Ask a question about January, and the system is only allowed to look at notes written by January. April's note is invisible to a January question — even though it's sitting right there in the chart.

Those two rules sound simple. Almost no medical database follows them. Following them perfectly, and proving it, is the entire project.

## 4. The three clocks

Every fact in medicine runs on more than one clock, and confusing them is where the cheating creeps in:

1. **When it happened** — the scan was taken on April 10.
2. **When we learned it** — the report was released on May 2. Between April 10 and May 2, that fact *existed* but nobody could act on it.
3. **When our system picked it up** — our software read the report on May 5.

A worked example from real research data, because datasets have the same problem as patients: a tissue sample collected **January 10**; the dataset released publicly **April 11**; a disease label added to it **May 20**; our software extracted that label **June 15**; the label corrected **July 1**. Five different dates, five different meanings. A system that uses April 11 for a label that only appeared May 20 has already leaked the future. CardioChrono keeps all five stamps separate, on every single fact.

## 5. The test case: a heart that gets better

Our main test story is a made-up patient, **HF-001** (made-up on purpose — see §7):

- **January:** scan shows pumping strength of **32%** — weak. Classification: serious heart failure (doctors call this **HFrEF**).
- **April:** another scan is taken — **44%** — but the report isn't released until later.
- **June:** a third scan — **52%**. 

Here's why this story is the perfect test. There's a real medical category for "heart failure that got better" (**HFimpEF**). You can only earn that label by looking *backward*: the heart must once have been weak (≤40%), then improved by at least 10 points, then crossed above 40%. **No single scan can tell you. Only the history can.**

So we ask the system questions a careless database would flunk:

- "What was his classification on January 20?" → *Serious heart failure.* (Only the January scan existed.)
- "Could the April scan be used in March?" → *No — it hadn't been reported yet.* (This is the leakage trap.)
- "It's June. Does he qualify as 'improved'?" → *Yes — and here is the chain of scans that proves it, in order.*
- "What if the first scan's result is later corrected?" → *The answer changes from that date forward — but January's answer stays exactly as it was, because in January that's what everyone honestly believed.*

A system that answers all of those correctly, and can show which notes it used for each answer, has passed the real test. A system that gets them right by peeking has failed the only test that matters.

## 6. The race: four runners

To prove our system adds something real — and to keep ourselves honest — we run the same questions against **four versions** of the system:

1. **The ordinary database** (no sense of time at all). It will leak the future constantly.
2. **The one-clock database** (knows when things *happened*, but not when they were *learned*). Better — still leaks.
3. **The two-clock database** (knows both clocks, but does nothing else clever). This is the honest rival: if this one answers everything as well as ours, our extra work isn't worth anything, and we should say so.
4. **CardioChrono** (both clocks, plus the sticky-note rules: never erase, corrections layered, "I don't know" as an allowed answer, and a receipt for every conclusion).

Three scores are pass/fail, no partial credit: **zero** future leakage, a receipt for **every** answer, and the ability to **replay any past date and get exactly the answer that date deserves**. The rest — how often each runner is right, how often it correctly says "I don't know," how well it tells a genuine improvement apart from two reports simply disagreeing — we measure and report honestly, whichever way they land.

## 7. Why the patients are made up

Our test patients are **synthetic** — invented by us, like crash-test dummies. Three reasons:

1. **Privacy.** No real patient's records are involved, so nobody's private information is at risk.
2. **We know the right answers.** Because we wrote the story, we know exactly what the system *should* say on every date. A real chart never comes with an answer key.
3. **We can build traps on purpose.** Delayed reports, corrections, missing scans, two doctors disagreeing — we can manufacture every nasty situation and watch whether the system survives it.

One honest limit, stated now so nobody overclaims later: passing our tests proves the *reasoning* is sound. It is **not** proof the system helps real patients — that would be a later, clinical study. (Separately, a scout program is searching public databases for real, reusable patient data until November 30. If it finds data we're allowed to use, we'll add it. If not, the crash-test dummies carry the project, and that's fine.)

## 8. The two halves of the machine

- **CardioEnrich** (Kalyani's existing work) is the **librarian**. It reads the labels on public research datasets — what disease, what kind of heart failure, whose tissue, which sex — and writes down what each label actually supports, refusing to guess when the label is silent. (Its most famous finding so far: in its first ten real heart datasets, the patients' sex was recorded as *unknown* in all ten. The librarian counted the silence instead of papering over it.)
- **Chrono** (the new layer) is the **timekeeper**. It takes the librarian's sticky notes — and the notes from a patient's chart — and enforces the dates, the layering, and the no-peeking rule.

Same sticky notes, two kinds of writers: research librarians and hospital charts. The notes are handled identically, but nobody confuses a dataset with a patient — a note about a *study* can never be used as a note about a *person*.

## 9. What the judges actually receive

For Phase 1 (due January 15, 2027): a **10-page paper** explaining all of this, plus an **ontology file**. The ontology is the sticky-note rulebook written in a language computers can check — it defines what kinds of notes exist, what dates each must carry, and which combinations are forbidden (for example: two notes claiming opposite heart-failure types for the same patient at the same time from the same evidence). A computer can verify the rulebook is self-consistent; the paper shows it answering the §5 questions correctly, against the three rival systems in §6.

## 10. What would make us lose — said out loud

- If the two-clock rival (§6, runner 3) answers everything as well as CardioChrono does, our extra machinery earns nothing, and the honest conclusion is that timestamps alone were enough.
- If any past-date answer changes when we replay it, the system has failed its core promise.
- If we can't produce a receipt — the exact notes and rules behind an answer — the answer doesn't count, however right it looks.

We wrote these down in advance so the project can fail honestly instead of succeeding vaguely.

---

*Companion documents: CARDIOCHRONO-RESEARCH-SPEC.md (the technical version of this guide, same content, full vocabulary) and PLAIN-ENGLISH-BRIEF.md (the running translation of day-to-day project emails).*
