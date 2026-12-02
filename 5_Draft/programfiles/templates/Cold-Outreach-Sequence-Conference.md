---
business: Human Skills Training
type: outreach-sequence
title: "Cold Outreach Email Sequence — Conference organizers (Machine 002 · Cluster 002 · The Human Conference Design)"
created: 2026-10-23
status: active
updated: 2026-11-13
email_1_source: "Gmail message <id> — Chris → claude@chrisdanilo.com, 2026-11-13 19:54Z, subject 'Question about your conference at ___ . . .'"
owner: Chris Danilo
machine: outreach-machine-002-conference
source_thread: "Gmail thread <id> — Chris → claude@chrisdanilo.com, 2026-10-23 17:00–17:03Z, subject '[Draft 1] Question about your conference at ___ . . .'"
related: ["[[Cold-Outreach-Sequence-CCR&R]]", "[[outreach-machine-002-conference/method]]", "[[HST-Conference-Experience-Map-v2-2026-10-15]]"]
tags: [outreach, email, conference, cluster-002]
---

# Cold Outreach Email Sequence — Conference organizers (Machine 002)

> ✅ **SINGLE SOURCE OF TRUTH FOR MACHINE 002 EMAIL COPY.** Same rule as the CCR&R sequence (Chris, 2026-08-11): all three emails live here and nowhere else; the machine pastes from this file verbatim; the templates change only when Chris changes them and says how. Transcribed verbatim — bold, underline, italics, links, line breaks — from the messages Chris sent to claude@chrisdanilo.com (Emails 2 and 3: 2026-10-23 · Email 1 v5: 2026-11-13). The Gmail signature is appended by Zapier at draft creation and is not part of the copy.
>
> **Versions as of 2026-11-13: Email 1 = v5 (Chris 2026-11-13: new copy, sent to claude@chrisdanilo.com as message `<id>`) · Email 2 = v1 · Email 3 = v1** (source message IDs: E1 v5 `<id>` · E2 `<id>` · E3 `<id>`). Email 1 v1–v4: `retired/Cold-Outreach-Sequence-Conference-v4-2026-11-10.md`.

**Sequence:** 3 emails · **Timing:** Email 1 → wait 7 days → Email 2 (reply on thread) → wait 7 days → Email 3 (reply on thread), per Machine 1's `sequence_gap_days: 7`.

> 🤖 **Machine-read format (2026-10-26):** `bin/followup_send.py` reads Email 2 and Email 3 from this file. It takes the block that starts with the line `Hey {Names},` (preceded by a blank line) and ends at the next `---`; `**bold**` becomes `<b>`, a `- ` list becomes `<ul>`, and a bold phrase listed in a *Link map* line becomes a hyperlink. Keep that shape when editing; the HTML blocks below Emails 2 and 3 are reference only. **Email 1 is different:** `5_Draft/programfiles/draft.py` ships the HTML block under "Email 1 — body HTML" exactly as written (only the greeting is filled in); the plain version above it is the readable copy, and a test checks the two say the same words. Gate 7 then checks that the first link in that HTML block arrives in the draft clean.
**Subject convention:** `Question about your conference at <short org name> . . .` — the shortening rule from the CCR&R sequence applies (the org's own short brand, else its formal name trimmed to its distinguishing words; always ` . . .`).
**Greeting convention:** Email 1 = bare first names, no salutation word (`Carrie and Stephanie,`). Emails 2 and 3 = `Hey <first names>,`.

---

## Email 1 — Introduction + Value Prop (v5)

**Subject:** `Question about your conference at {Short} . . .`
**Attachments:** `HST_WorkshopInAction.gif` — **inline**, after the third bullet list (the one ending "…at the end of the day") and before "I've been having good results…" (Zapier cannot embed it; Chris drops it in by hand, same as Machine 1) · `SpeakerGuide_2027.pdf` — attachment, pulled fresh each run by the Zapier attachment lookup from source message `<id>` (the copy Chris attached to the v5 template email: exported 2026-10-23, 3,524,987 bytes. Until 2026-11-13 the machine attached the older 2026-10-15 export from message `<id>`).
**Link map (the bold phrase is a hyperlink):** `chrisdanilo.com/humanconference` → **https://chrisdanilo.com/humanconference**
**Formatting key:** `**bold**` = bold · `<u>**bold**</u>` = bold + underlined (the two list headings only) · no italics anywhere in Email 1.

{Names},

My name is Chris Danilo and we haven't met yet.

I'm reaching out to find **the right person to talk to about your conference** and **keynotes.**

For the last few years, I've been training educators on "**Human Skills**."

What I've noticed is that most conference organizers want to create conferences that attendees don't want to miss.

<u>**They want:**</u>

- Relevant information
- Entertaining and inspiring keynotes
- Learning that converts to useful action

<u>**But what I mostly see is:**</u>

- **Cringy icebreakers**
- Keynotes **all about the speaker**
- Inspiration that **fades after a few days**

👇 So, I've been designing conferences and keynotes that:

- **Connect audiences** based on **what they actually care about**
- **Prime brains for learning** with **experiential learning** techniques
- **Tie the content together** and into **action** at the end of the day

[▶ `HST_WorkshopInAction.gif` — inline, 480×270, here]

I've been having good results with **ChildCare Aware** chapters and **CCR&R**s across the US, so I'm reaching out to groups like yours who have similar audiences and goals.

**Is it worth a conversation to see if there's a fit?**

Either way, thanks for the important work you're doing,

c

**chrisdanilo.com/humanconference**

P.S. I attached an easy-to-share and review Speaker Guide if you're interested in pricing or logistics details, too.

### Email 1 — body HTML, v5 (the machine renders exactly this, greeting substituted; bold and underline tags copied from Chris's message `<id>`; newline-separated tags so Zapier's plain-text part keeps the bullets apart; Chris inserts the GIF by hand after the third `</ul>`)

```html
<div dir="ltr">
<div>
<p>{Names},<br><br>My name is Chris Danilo and we haven&#39;t met yet.</p>
<p>I&#39;m reaching out to find <b>the right person to talk to about your conference </b>and <b>keynotes.</b></p>
<p>For the last few years, I&#39;ve been training educators on &quot;<b>Human Skills</b>.&quot;</p>
<p>What I&#39;ve noticed is that most conference organizers want to create conferences that attendees don&#39;t want to miss.</p>
<p><u><b>They want:</b></u></p>
<ul>
<li>Relevant information</li>
<li>Entertaining and inspiring keynotes</li>
<li>Learning that converts to useful action</li>
</ul>
<p><u><b>But what I mostly see is:</b></u></p>
<ul>
<li><b>Cringy icebreakers</b></li>
<li>Keynotes <b>all about the speaker</b></li>
<li>Inspiration that <b>fades after a few days</b></li>
</ul>
<p>👇 So, I&#39;ve been designing conferences and keynotes that:</p>
<ul>
<li><b>Connect audiences</b> based on <b>what they actually care about</b></li>
<li><b>Prime brains for learning </b>with <b>experiential learning </b>techniques</li>
<li><b>Tie the content together </b>and into <b>action</b> at the end of the day</li>
</ul>
<p>I&#39;ve been having good results with <b>ChildCare Aware</b> chapters and <b>CCR&amp;R</b>s across the US, so I&#39;m reaching out to groups like yours who have similar audiences and goals.</p>
<p><b>Is it worth a conversation to see if there&#39;s a fit?</b></p>
<p>Either way, thanks for the important work you&#39;re doing,</p>
<p>c</p>
<p><b><a href="https://chrisdanilo.com/humanconference" target="_blank">chrisdanilo.com/humanconference</a></b></p>
<p>P.S. I attached an easy-to-share and review Speaker Guide if you&#39;re interested in pricing or logistics details, too.</p>
</div>
</div>
```

### v4 → v5 — Chris, 2026-11-13 (new copy, taken from the message he sent to claude@chrisdanilo.com, `<id>`)

| Part | v4 (until 2026-11-13) | ✅ v5 |
|---|---|---|
| Who I'm looking for | the right person to talk to about **your conference.** | **the right person to talk to about your conference** and **keynotes.** |
| Human Skills line | "…training educators across the country on…" | "…training educators on…" |
| Thesis | "What I've found is: Most conferences are **all about the speaker** or **all about the information**." | "What I've noticed is that most conference organizers want to create conferences that attendees don't want to miss." then two bold + underlined headings, 3 bullets each: <u>**They want:**</u> and <u>**But what I mostly see is:**</u> |
| Offer bullets | 4 results (connection / highly engaged / action / activates the presenters you've already booked) | 3 (Connect audiences / Prime brains for learning / Tie the content together), introduced by "👇 So, I've been designing conferences and keynotes that:" |
| Video | "Here's a video of what it looks like:" + the YouTube link | removed |
| Sign-off | Be well, | Either way, thanks for the important work you're doing, |
| Link | none | **chrisdanilo.com/humanconference** (bold, linked) on its own line under "c" |
| P.S. | "…Speaker Guide, too." | "…Speaker Guide if you're interested in pricing or logistics details, too." |
| Speaker Guide file | the 2026-10-15 export | the 2026-10-23 export (the one attached to the v5 message) |

Two typos in the message were fixed on Chris's instruction the same day (2026-11-13, "Good catch on the typos. Please fix."): bullet 3 under "They want:" now starts with a capital ("Learning that converts to useful action"), and bullet 2 under "But what I mostly see is:" reads "Keynotes **all about the speaker**" (the message had "all about" twice). Everything else is word for word as sent.

Every earlier Email 1 version (v1–v4) and its change tables: `retired/Cold-Outreach-Sequence-Conference-v4-2026-11-10.md`.

---

## Email 2 — Short Follow-Up (v1)

**Subject:** reply on the Email 1 thread (Gmail supplies it).
**Attachments:** none. (In Chris's test send the GIF rode along inside the quoted history; Zapier reply drafts carry no quoted history, so nothing is attached — same as Machine 1.)

Hey {Names},

Is it worth a quick chat to see if this kind of **high-engagement**, **experiential conferences** and **keynotes** might be a good match for your goals?

No hard feelings if the timing is no good right now, I know you must have a lot on your plate.

Thanks for your hard work,

c

P.S. Since I know all early childhood educators are busy and often DIY their conferences, I made this YouTube Video Tutorial on **how to design top notch events that actually change behavior**. You can steal it, share it, and adapt it for your unique team. Hope this helps.

---

**Link map (the machine hyperlinks the bold phrase):** `how to design top notch events that actually change behavior` → **https://www.youtube.com/watch?v=cy5yGGApzDY**

Reference HTML as Chris sent it (not what the machine renders — the machine renders from the text above):

```html
<div dir="ltr"><div dir="ltr"><div><p>Hey {Names},</p><p>Is it worth a quick chat to see if this kind of <b>high-engagement</b>, <b>experiential conferences</b> and <b>keynotes </b>might be a good match for your goals?</p><p>No hard feelings if the timing is no good right now, I know you must have a lot on your plate.</p><p>Thanks for your hard work,</p><p>c</p><p>P.S. Since I know all early childhood educators are busy and often DIY their conferences, I made this YouTube Video Tutorial on <b><a href="https://www.youtube.com/watch?v=cy5yGGApzDY" target="_blank">how to design top notch events that actually change behavior</a></b>. You can steal it, share it, and adapt it for your unique team. Hope this helps.</p></div></div></div>
```

---

## Email 3 — Value Gift + Graceful Close (v1)

**Subject:** reply on the Email 1 thread.
**Attachment:** `HST_3PackStarterKit.pdf` (7.2 MB) — attached by Zapier at creation, pulled fresh from source message `<id>` (or Machine 1's `<id>`). 🔴 As in Machine 1: **this email is incoherent without the attachment — no send-as-is fallback.**

Hey {Names},

I'm sure you've got a lot going on, so to respect your inbox, I won't send any more emails.

Instead, I'll gift you with this **Human Skills Starter Kit.**

Inside, it has:

- **10 Questions** That Stop **Small Talk**
- **3 Phrases** For **Difficult Conversations**
- **1 Technique** To Start Meetings Instead Of A Cheesy Icebreaker

Please: steal it, share it, re-interpret it, and use it as much as you want.

**It's yours.**

If you decide down the road that I might be useful to you, I'm easy to find.

Hope this helps,

c

---

Reference HTML as Chris sent it:

```html
<div dir="ltr"><div dir="ltr"><p>Hey {Names},</p><p>I&#39;m sure you&#39;ve got a lot going on, so to respect your inbox, I won&#39;t send any more emails.</p><p>Instead, I&#39;ll gift you with this <b>Human Skills Starter Kit.</b></p><p>Inside, it has:</p><ul><li style="margin-left:15px"><b>10 Questions</b> That Stop <b>Small Talk</b></li><li style="margin-left:15px"><b>3 Phrases</b> For <b>Difficult Conversations</b></li><li style="margin-left:15px"><b>1 Technique</b> To Start Meetings Instead Of A Cheesy Icebreaker</li></ul><p>Please: steal it, share it, re-interpret it, and use it as much as you want.</p><p><b>It&#39;s yours.</b></p><p>If you decide down the road that I might be useful to you, I&#39;m easy to find.</p><p>Hope this helps,</p><p>c</p></div></div>
```

---

## Differences from the CCR&R sequence (for the record, not for editing)

| | CCR&R (Machine 1) | Conference (Machine 2) |
|---|---|---|
| Subject | `Question about PD/Training at X . . .` | `Question about your conference at X . . .` |
| Who I'm looking for | "the right person to talk to about PD and training" | "the right person to talk to about your conference and keynotes" |
| Thesis | "Human Skills will be most important in an AI-powered world." | "…most conference organizers want to create conferences that attendees don't want to miss." (They want: / But what I mostly see is:) |
| Results bullets | 4 (coaches / difficult conversations / burnout / stick together) | 3 (connect audiences / prime brains for learning / tie the content together into action) |
| Email 1 link | the YouTube video of a workshop in action | no video — a bold link to chrisdanilo.com/humanconference under the sign-off |
| Email 1 sign-off | "Be well," | "Either way, thanks for the important work you're doing," |
| Social proof | NAEYC, ChildCare Aware chapters, CCR&Rs | ChildCare Aware chapters, CCR&Rs |
| Attachment | HST_Flyer.pdf | SpeakerGuide_2027.pdf |
| Email 2 ask | "…experiential training could be useful to you and your team's goals?" | "…experiential conferences and keynotes might be a good match for your goals?" |
| Email 2 P.S. | "often hire trainers from within… how to design top notch training that actually changes behavior" | "often DIY their conferences… how to design top notch events that actually change behavior" (same video) |
| Email 3 | "I'll leave you with…" / "…want a professional trainer, I'm easy to find." | "I'll gift you with…" / "…that I might be useful to you, I'm easy to find." |
