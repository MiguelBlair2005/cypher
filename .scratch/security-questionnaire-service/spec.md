# Spec: Security questionnaire response service

Status: ready-for-agent

## Problem Statement

Small B2B SaaS teams lose deals when a larger prospect sends a SIG Lite, CAIQ, or custom security questionnaire with more than 100 questions. The answers already exist in the team's own setup, but assembling them into a complete, consistent response takes days. Published rates for this work are $750 to $1,500 per form, delivered in about seven business days. A solo operator has no audience and no named domain advantage, so the first customers have to come from public sources, and the delivery cost has to be far lower than a human-only provider's.

## Solution

Sell a completed security questionnaire response plus a reusable answer library. Agent-first delivery turns the Buyer's questionnaire and existing docs into a full draft in minutes; the Buyer reviews, approves, and submits it. The operator starts with a service, not an app, and productises only the parts that repeat.

The first offer is priced at $750, rising to $1,500 once the service is proven. Buyers are found through public posts where teams ask about questionnaires. The opening move in each thread is a free draft of the first ten questions, followed by the paid offer. Volume is 20 targeted messages a week. A single one-page offer backs the messages. Payment is by invoice after delivery.

## User Stories

1. As an operator, I want to find Buyers with an open security questionnaire, so that I can reach people with the problem right now.
2. As an operator, I want to reply to a public post with a free draft of its first ten questions, so that the Buyer sees the value before paying.
3. As an operator, I want the free draft to use only facts the Buyer has published, so that I do not invent their security posture.
4. As an operator, I want to link a one-page offer from each reply, so that the Buyer can see the price and scope without a call.
5. As an operator, I want to send 20 targeted messages a week, so that I can learn what lands without building an audience first.
6. As an operator, I want to track which posts were contacted and what happened, so that I do not repeat the same approach blindly.
7. As a Buyer, I want to understand what I get for $750, so that I can decide without a sales call.
8. As a Buyer, I want to send a questionnaire and my existing docs, so that I do not have to re-explain my setup.
9. As a Buyer, I want every question answered in the format the prospect sent, so that I can forward the response without rewriting it.
10. As a Buyer, I want gaps flagged explicitly, so that I know which answers need my input before I send anything.
11. As a Buyer, I want no invented claims about my security posture, so that I do not sign a response that misrepresents my company.
12. As a Buyer, I want a reusable answer library alongside the response, so that the next questionnaire costs me less effort.
13. As a Buyer, I want to approve the final draft myself, so that I stay in control of what goes to the prospect.
14. As a Buyer, I want to submit the response under my own account, so that the operator never needs my credentials.
15. As a Buyer, I want an invoice after I approve, so that I pay for a finished deliverable.
16. As an operator, I want a repeatable intake format, so that each new Buyer costs less to onboard.
17. As an operator, I want the answer library to carry forward between Buyers only where the facts are mine to reuse, so that I do not leak one Buyer's answers to another.
18. As an operator, I want to see how many replies turn into paid work, so that I can tell whether the motion works within 90 days.
19. As an operator, I want to raise the price to $1,500 after the service is proven, so that the early discount pays for the first customers.
20. As an operator, I want to know which question types recur, so that I can productise the common path later.
21. As an operator, I want to avoid compliance guarantees, so that I am not selling a legal or audit claim.
22. As an operator, I want the only testable boundary to be the finished draft, so that I can verify the service without inspecting internal steps.
23. As an operator, I want the free preview to be the same artifact as the full draft, so that the preview stays honest.
24. As an operator, I want to stop after a few paying customers and a repeatable delivery process, so that the 90-day goal stays concrete.

## Implementation Decisions

- The deliverable is a completed questionnaire response plus a reusable answer library, both text artifacts.
- Agent-first delivery is the advantage: draft cost and turnaround are visible to the Buyer in the price and reply time.
- One test seam, at the buyer-visible draft: questionnaire and Buyer docs in, answered draft with gap flags out.
- The free first-ten-question preview is a subset of that same artifact, not a separate system.
- Buyer approves and submits; the operator does not act under the Buyer's account.
- No compliance, certification, or approval guarantee is offered.
- An answer library is produced per Buyer; reusable material is kept generic and never carries facts from one Buyer into another's response.
- Outreach runs from public posts, 20 targeted messages a week, with a single one-page offer linked from each.
- Payment is invoice after approval; no checkout or payment system is built.
- The first offer is $750, moving to $1,500 once proven.
- Work beyond this segment is deferred until the delivery process repeats.

## Testing Decisions

- A good test looks only at the buyer-visible draft: every question has an answer or an explicit gap flag; every answer traces to a fact the Buyer supplied; nothing is invented; the format matches the inbound questionnaire.
- Tests use a real questionnaire drawn from a public post and a small set of representative Buyer docs, including one case with missing information.
- The free preview is checked against the same criteria, limited to the first ten questions.
- No unit tests of internal prompting or drafting steps; those are implementation details behind the single seam.
- Prior art: none. This repo has no existing code or test suite, so the first tests are acceptance-level checks of the draft artifact.

## Out of Scope

- Building an app, portal, or checkout before the service is validated.
- Submitting questionnaires on the Buyer's behalf or holding their credentials.
- SOC 2 certification, audit opinions, or any compliance guarantee.
- App-store rejection triage, accessibility fixes, and Merchant Center cleanup. Those were researched and ranked, but are not the first offer.
- Automatic reuse of one Buyer's answers in another Buyer's response.
- Hiring, aggregating other providers, or paid acquisition.

## Further Notes

- Source material for segment choice: `.scratch/research/agent-first-service-opportunities.md`, checked 28 November 2026. It ranked security questionnaire responses first for fit with agent-first delivery.
- Published market price used for the offer: $750 for the first five teams, then $1,500, for one questionnaire up to 150 questions with a reusable answer library and written policies.
- Terminology comes from `GLOSSARY.md`: "Buyer" and "agent-first delivery".
