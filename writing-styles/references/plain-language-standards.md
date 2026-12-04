# The two standards behind Style 2

<img src="../assets/icons/book-open-01.svg" width="20" height="20" alt="" /> Style 2 rests on two published standards. This page says what each one actually is and requires, in paraphrase, and then states plainly where this skill's house setting departs from them. Anyone adopting the strict form can do so from the standards themselves; the credits and links are in [`sources-and-urls.md`](sources-and-urls.md).

## ISO 24495-1: Plain language

ISO 24495-1:2023, *Plain language — Part 1: Governing principles and guidelines*, is the international standard for plain language, published by ISO (Technical Committee 37). It is written for authors of documents in any sector, not only technical ones.

Its content, paraphrased: plain language is communication whose wording, structure, and design are so clear that intended readers can readily find what they need, understand what they find, and use that information. The standard organizes its guidance around four governing principles:

1. **Relevant** — readers get the information they need (and not a burden of what they do not).
2. **Findable** — readers can find what they need: structure, headings, and navigation serve the reader's task.
3. **Understandable** — readers can understand what they find: familiar words, clear sentence construction, tone appropriate to the audience.
4. **Usable** — readers can use the information to do what they came to do.

Beneath the principles sit practical guidelines on process, audience analysis, structure, word choice, sentence design, and evaluation. The standard is a framework of principles and guidelines; it does not impose a controlled vocabulary or a fixed sentence rulebook. That is the other standard's job.

## ASD-STE100: Simplified Technical English

ASD-STE100, *Simplified Technical English*, is maintained by ASD (the AeroSpace and Defence Industries Association of Europe) through its Simplified Technical English Maintenance Group (STEMG). It began in the aerospace industry, to make maintenance documentation unambiguous for readers who are often not native English speakers, and is now used across many technical sectors.

STE has two parts:

- **A controlled dictionary** of approved words. Each approved word has an approved meaning, and writers use only that meaning; words not in the dictionary are not used in their place, and technical names and verbs follow stated rules instead.
- **A set of writing rules** (53 in recent issues) covering sentence construction, verb forms, and procedure writing. The best-known effects, paraphrased: keep sentences short (a general ceiling of about 20 words for descriptive text, 25 for procedures), put one idea in one sentence, use the active voice, use the infinitive and simple constructions over complex ones, avoid stacked nouns, and write warnings and steps in a fixed, unambiguous form.

The specification itself is available from ASD at no charge on request; the dictionary and rules are its substance, and this skill does not reproduce them. Adopters who need full compliance should work from the official text.

## The house setting used by this skill — and its honest limits

Style 2 says "ASD-STE100 at the 80% setting." That phrase is this skill's own coinage, and it means something specific:

- **In full:** the sentence and structure discipline — short sentences, one idea per sentence, active voice, no semicolons, summary leads, terms glossed on first use — plus the ISO 24495-1 principles as the governing test of any document.
- **Applied selectively:** the controlled dictionary. Recurring technical terms get one approved plain wording each, recorded in the local amendment; the dictionary is not enforced as a total ban on unlisted words.

Why not 100%: full STE compliance suits maintenance procedures written for translation and for safety-critical reading. Collaboration surfaces like issue trackers and code review carry discussion, hypotheses, and quoted evidence, where a total vocabulary ban costs more clarity than it buys. Teams whose surfaces are safety-critical, translated, or contractually STE-bound should run the standard at full strength instead, and record that choice in their local amendment.

What the 80% setting never licenses: long multi-idea sentences, passive constructions that hide the actor, unglossed jargon aimed at a mixed audience, or evidence edited to read better. Those are the failures the discipline exists to prevent.
