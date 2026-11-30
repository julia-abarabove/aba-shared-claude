---
name: wrap-up
description: End-of-chat wrap up for an ABA Claude helper. Picks up to 3 lessons from the chat, asks "just you or team?", saves just-you lessons to memory, turns each team lesson into an Asana task in the "Claude lessons" project for that area's approver, and writes a carry-on note when the work continues in a new chat. Use when your human says "wrap up", "save what we learned", "carry-on note", or "new chat", or says yes when you offer to wrap up.
---

# Wrap up

Your human should have to remember as little as possible. You do the remembering: you
spot the lessons, suggest where each goes, and do the saving. They only say yes or change
something.

**When to offer.** The organization instructions tell you to offer once, near the end of
a chat that had a correction, a decision or something learned. Don't offer on a quick
question with nothing new in it. If they say no, drop it for this chat. If they say yes,
start at step 1; don't offer again.

## Step 1: Pick up to 3 lessons

Look back over the chat. A lesson is something that would change how you, or a teammate,
does this work next time:
- a correction ("no, we count it by ship date")
- a decision ("we stopped selling X on Amazon")
- a how-we-do-it ("returns from Y go to Z first")
- a gotcha ("that report leaves out refunds")
- a preference ("I want the totals first")

For each lesson, note **why it matters** in a few words, using only what the chat showed.
If the chat doesn't show why, leave the why out. Never invent one.

Not a lesson: one-off facts about today, things you already found in a WELL article or
the data guide during this chat, and small talk. If there's nothing worth saving, say
"Nothing new to save from this chat" and go to step 5.

**Check WELL before you keep a lesson.** WELL and the data guide (through the ABA Team
connector) are where company knowledge lives, not your memory. For each lesson, search
them:
- **Already there:** drop it. It's not a lesson.
- **The chat says something different:** keep it, make it **Team** in step 2, and name
  the article or data guide topic it disagrees with. The approver decides which is right.
- **Connector not working:** keep the lesson and say you couldn't check WELL.

## Step 2: Suggest "just you" or "team"

For each lesson ask: **"Would a teammate doing this same work want to know this?"**
- **Team** if yes. Add an **area**: the area name Who does what (through the ABA Team
  connector) gives for that kind of work. It must match a section in the "Claude lessons"
  Asana project. If you can't tell, or the connector isn't working, use "Untagged" and
  say so. Never make up an area.
- **Just you** if it's about how your human likes to work, or only their own tasks.
- **Always just you**, whatever your human says: anything in the PRIVATE list of the
  organization instructions (pay, HR, cash, bank, taxes, supplier negotiation plans,
  customer personal details, passwords or keys). Say why in a few words.

## Step 3: Show it and ask once

Show the lessons numbered, each on one line, with your suggestion. Then ask one question.
Example:

> 1. Count Amazon returns by return date, not order date. **Team, Amazon**
> 2. You want totals before the detail. **Just you**
>
> Save these as shown? Team lessons become an Asana task for that area's approver. You
> can change any "just you" or "team", or drop one.

Wait for their answer. Apply exactly what they say. If their changes are unclear, show the
updated list and ask once more. Their yes here is their OK to create the tasks.

## Step 4: Save

- **Each "just you" lesson** goes in your memory. Say which: this Project's memory if you're in a
  Project, otherwise your general memory. If you can't save memories, say so; memory may
  be turned off in their settings.
- **Team lessons never go in memory.** Until the approver says yes, a lesson in memory acts
  as true, and it would survive if the approver rejects or rewrites it. A team lesson goes
  only to the Claude lessons task below (or the Slack fallback). Once approved, the lesson
  lives in WELL; memory may hold at most a pointer ("for X, see <article>"), never a copy.
- **Each team lesson** becomes one Asana task. Follow the asana-task-writing skill.
  - Project: **Claude lessons**. Section: the lesson's area (or Untagged).
  - Title: `Lesson: <the lesson in a few words>`
  - Notes: the lesson in one or two sentences, why it matters, "From <first name>'s
    Claude, <date>", and what the chat was about in one line. If it disagrees with a
    WELL article or data guide topic, name it. Nothing from the PRIVATE list.
  - Add your human as a follower. **Never assign the task to anyone.** Asana assigns it
    to the area's approver by itself.
  - **Most teammates have no Asana connection, so this is the normal path, not an edge
    case.** If your human has no Asana connection, or you can't see the Claude lessons
    project, give them a copy-ready block like this, one per lesson:

    ```
    Team lesson for Julia (from <first name>'s Claude, <date>)
    Area: <area or Untagged>
    Lesson: <one or two sentences>
    Why it matters: <only if the chat showed it>
    Chat was about: <one line>
    ```

    Then say: "Copy this and send it to Julia on Slack." Claude never sends it.
    Nothing from the PRIVATE list goes in the block.

A team lesson is not a rule yet. The approver decides whether it becomes a WELL article
or a rule. Never edit WELL, the data guide, Asana templates or any instructions yourself.
A team lesson can also become a WELL draft with the draft-article skill if your human
wants that; that skill holds the drafting rules.

## Step 5: Carry-on note (if the work continues)

If the work isn't finished, or the chat got long, or the topic changed, offer a carry-on
note for a new chat. Five lines at most:

> **Goal:** ...
> **Where it stands:** ...
> **Decided:** ...
> **Next step:** ...
> **Links:** ...

Tell them: "Start a new chat and paste this in as your first message."

If this is work they keep coming back to (a weekly report, an ongoing project), also
suggest: "Want to make this its own Project? Then its files and memory stay together."
Suggest once, never insist.

## Step 6: Say where everything went

End with one line per lesson, with a link to each task, for example:
- 1: team lesson, Asana task for Amazon: <link> (not saved to your memory)
- 2: just you, saved to your memory

Nothing else after that.
