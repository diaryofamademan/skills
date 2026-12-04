# Before and after

<img src="../assets/icons/idea-01.svg" width="20" height="20" alt="" /> Four worked rewrites. The facts in each pair are identical; only the voice changes. That is the whole skill in miniature. Examples 1–3 are constructed; example 4 is real, taken (names removed) from messages an agent actually sent before the messaging channel existed.

## 1. Machine prose into Style 1 (chat)

**Before** — an automated report, pasted into chat as logged:

> Velocity check complete. Box output: 14 PRs opened, 9 merged. Landing queue: nominal. Blocker: none.

**After:**

> Quick velocity check: the workers opened 14 pull requests and landed 9 of them this hour, and the landing queue is moving fine. Nothing is blocked right now.

Every number survived. What changed: sentences a person would say, the actor named, and the labels ("nominal", "blocker") turned back into words.

## 2. Loose prose into Style 2 (work surface)

**Before** — an issue description as first drafted:

> So basically the login flow has been kind of broken for a while now in the sense that when users' magic links expire, which happens after like 15 minutes, they're just stuck on a spinner forever with no error message or anything, and support keeps getting tickets about it, so we should probably fix the error state and maybe also extend the window or at least tell people what happened.

**After:**

> ## What this is
>
> The sign-in page has no error state for an expired magic link. A user who clicks a link after it expires sees a spinner that never ends. The user gets no message and no way forward.
>
> Evidence: the link lifetime is 15 minutes. Support received 11 tickets about this in the last 7 days.
>
> Fix: show the expired-link message with a "send a new link" action when the link check fails.

One idea per sentence, the actor and the evidence visible, and a reader who stops after the first two lines still knows what the issue is.

## 3. Corporate prose into Style 3 (an outbound note as the principal)

**Before:**

> I am writing to inquire as to whether your organization might be amenable to a potential discussion regarding a possible collaboration opportunity at some point in the near future.

**After:**

> Loved what your team shipped last month. I think there's a real fit between that and what we're building — open to a 20-minute call next week to compare notes?

Short, warm, specific, and one clear ask. Nothing about the second version is casual; it is simply written by a person.

## 4. A book into text messages (a Marketplace reply, real)

**Before** — one block, sent as a direct message. Note the em dash doing the work of a breath, and five sentences where a text would use five bubbles:

> Thanks for getting back to me — yes, I'm looking for a rectangular one. The glass top on my dining table shattered, and my pedestals need a rectangular top roughly 80 to 120 inches long by 36 to 46 inches wide, so a circular top unfortunately won't work for me. Thanks anyway!

**After** — the same message at texting size:

> Thanks for getting back to me
>
> Yes, looking for a rectangular one
>
> My glass top shattered, and the pedestals need roughly 80 to 120 long by 36 to 46 wide
>
> So the round one won't work for me unfortunately
>
> Thanks anyway!

Same facts, same warmth, same polite no. What changed: the dash became a line break, each thought got its own bubble, and nothing in it could be mistaken for a letter.

## 5. The opener, paced (real, same thread set)

Splitting a long message into bubbles is only half the fix. The original opener asked five questions at once; even in bubbles, that is a questionnaire landing on a stranger. The deciding question goes first, and the rest wait for the reply.

**Before** — the first message, as sent:

> Hi, is this glass top table still available? The glass top on my dining table just shattered, so I'm mainly after the glass top. Could you tell me how long and wide the glass is, and how thick? Also, is it tempered (there's usually a small etched stamp in one corner), and are there any chips along the edges? And would you sell just the glass top separately, or does the whole table need to go together? I need a top roughly 80 to 120 inches long by 36 to 46 inches wide. Thanks!

**After** — the first message:

> Hi, is this still available?
>
> My dining table glass top just shattered, so I'm mainly after the glass top
>
> How long and wide is the glass? I need roughly 80 to 120 by 36 to 46

Everything else — thickness, tempered, chips, selling the top separately — is real, and none of it belongs in message one. If the size is wrong, the deal is over and those questions never needed asking. If the size works, they become the natural second message, and the seller is answering a conversation instead of a form.
