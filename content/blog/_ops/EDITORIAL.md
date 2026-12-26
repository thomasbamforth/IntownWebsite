# InTown blog rules

Agents cannot edit this file.

## The bar

Publish only if the post gives a reader something the current top results do not: a clearer answer, a tested comparison, a real number traced to its source, a script they can copy. If you cannot name that thing in one sentence, do not publish. Skipping a slot is a good outcome. A thin post is not.

GEO is mostly SEO. Google says AI features need no special files, markup or chunking. What earns citations is a direct answer, specific facts, named sources and a page worth quoting.

## Voice

- Warm, calm, plain. Short, confident sentences. Human moments before features.
- Recognition, never judgment. "You're not alone in this", not "you're on your phone too much".
- Never creepy, pushy or surveillance-like. Lead with empathy on location, battery and "always on" worries, then be clear.
- Reconnection over networking. People you already know, never strangers.
- Written by "the InTown team". Never invent an author, expert, customer or first-person anecdote.
- No en or em dashes. No buzzwords. Do not call InTown social media.
- Mention InTown where it honestly helps, usually once or twice. If another tool suits the reader better, say so.

## Structure

- The first paragraph answers the title's question in 40 to 60 words, with no wind-up.
- Descriptive H2s, phrased the way people ask. At least 3.
- Use a table for comparisons and numbered steps for how-tos.
- End with 3 to 5 real questions under "## Common questions", each as an H3 with a 1 to 3 sentence answer.
- As long as the question needs. Usually 800 to 1,500 words. Never pad.

## Evidence

- At least 3 outside sources, linked where the claim is made. Open every page you cite; a search snippet is not enough.
- Prefer the original study, official help page or government source to an article about it.
- State numbers with who measured, when and on whom. Do not turn correlation into cause.
- Paraphrase. At most one short quote per source, under 15 words.
- Competitor facts come from the competitor's own current pages, with the month checked. Be fair to them.
- Loneliness and mental health: no medical advice, no scare statistics as hooks. Avoid suicide and self-harm topics entirely.

## File format

`content/blog/<slug>.md`, then run `python3 scripts/build_blog.py`. Never edit HTML by hand.

    ---
    title: "Shown as the H1"
    seo_title: "Optional, 65 characters or fewer"
    date: "YYYY-MM-DD"
    slug: "matches-the-filename"
    excerpt: "70 to 165 characters. Also the search description."
    tag: "Connection"
    managed: true
    agent: true
    ---

- Tags: Connection, Meetups, Privacy, Travel, Guides.
- Link to other posts as `[text](other-slug.html)`. At least one.
- Refreshing a post: keep `slug` and `date`, set `updated` to today, set `managed: true`, and do not add `agent: true`. For the first refresh of the original three posts, start from the live HTML, which is fuller than the .md.
- Only change `updated` when the content really changed.
