# Topic backlog

Agents keep this current. Order is priority. No search volumes are listed because none have been measured yet; reorder once Search Console has data.

Status: next, queued, on hold (with what it waits for), live, dropped (with a reason).

## Refresh first

The original three posts make claims without sources.

| Post | What to fix | Status |
|---|---|---|
| spontaneous-meetups | "Science backs it up" and "Memory researchers have found" cite nothing. Find the research or cut the claims, and soften the title if the evidence does not support "better". It ends on a download pitch: give the reader one message to send a friend today. The exact-location post links here. | next |
| privacy-first-location-sharing | Worst post on the site: it contradicts FACTS.md on the topic readers worry about most. Remove every data-handling claim, "friend groups", "a few city blocks" (the radius is 0.5 to 5 miles) and "followed and follow you back" (it is mutual phone contacts). Do not promise "two taps". Pull request 25 removes the "What We Don't Store" section but leaves "no record is kept" and "never stored". Goes first as soon as 25 is merged or closed. | on hold: pull request 25 edits the same file |
| reconnecting-with-old-friends | Remove "early InTown users report". Source or cut the network-decay and "half the time" claims. Also "a few blocks" and the unsourced "reply bias" section. | queued |
| friends-nearby-without-exact-location | Light fix, not urgent. The Snap Map cell "Until you haven't opened the app for 24 hours" is hard to read. The table leaves out small apps with the same promise as InTown, such as ANEAR, so it flatters us. Fix the cell; the new "Which apps tell me" topic covers the rest. It also closes on settings and privacy questions, so the messages to send a friend get lost in the middle. End on one of them. | queued |

## New posts

| Question to answer | Reader | Angle others miss | Status |
|---|---|---|---|
| How can I tell when friends are nearby without sharing my exact location? | Wants the benefit, wary of tracking | Compare what each app actually reveals: exact pin, area or distance. One table from each product's own help pages, covering Find My, Snap Map, Instagram Map and InTown | live: friends-nearby-without-exact-location |
| Which apps tell me when friends are nearby? | Wants a heads-up, ready to pick an app | A fair comparison of small friend-alert apps (InTown, ANEAR, WhosClose, others): what each one alerts on, what friends see, platforms, and whether it is still updated. Say when a rival fits better. Do not repeat the settings steps in the exact-location post; link to it | next |
| How do I find out which friends live in a city I'm visiting or moving to? | Travelers and movers | Step by step for contacts, Facebook and Instagram, plus a message to send | queued |
| How do I see friends on a short trip home without overcommitting? | Visiting their hometown for a few days | A who, when and where plan for a short stay, with messages for the people you can and cannot see | queued |
| What should I text a friend I haven't spoken to in years? | Anyone nervous about reaching out | Copyable messages by situation, with research on how reaching out is received, plus a 3 minute warm-up: message a few current friends first | queued |
| How do I ask a friend to hang out when I'm nearby right now? | Close to a friend with a spare hour | Short messages by how much time you have, each with an easy way to say no, and what research found about turning down invitations. Not a second case for spontaneity: link to spontaneous-meetups for that | queued |
| How do I say no when a friend asks for my location? | On the fence about sharing | Copyable replies by situation, lighter options to offer instead, and when sharing is a good idea | queued |
| How do I stop sharing my location without anyone knowing? | Socially anxious sharers | What each app does and does not tell the other person, by app and system version | on hold: drafted in pull request 29, closed so a different topic goes first. Do not rewrite or reopen it until a post about meeting up is live |
| How do I turn "we should hang out" into a real plan? | Busy 22 to 35s | The reply to send when it stalls: one day, one place, a short time. Includes what to do when plans keep getting canceled | queued |
| How do I ask a friend to go for a walk instead of drinks? | Wants to catch up outside | Messages by friend and by season, and what to offer a friend who dislikes walks | queued |
| What replaced Zenly? Alternatives by what you used it for | Former Zenly users | Sort by live map, family safety or meeting up; say plainly when InTown is the wrong fit | queued |
| Why does Find My show a friend's location as approximate? | iPhone users reading a circle on a map | Separate a weak signal from a deliberate setting, from Apple's own pages. Link to the exact-location post, do not repeat it | queued |
| How do I keep college friends after graduation? | Recent grads | A light routine for friends spread over several cities | queued |
| Does background location drain your battery? | Worried about always-on apps | What Apple and Android document, and how to check your own phone | queued |
| I moved back to my hometown. How do I reconnect? | Returning movers | First-month plan using ties you already have. Staying for good, unlike the short trip topic | queued |
| How often do you need to see friends to stay close? | Drifting friendships | What the studies measured and where they fall short | queued |
| A friend was in town and didn't tell me. Should I say something? | Feeling left out | Kind readings first, then what to say, then how to make it easier next time | queued |
| Find My vs Snap Map vs InTown: what do friends see? | Privacy-minded iPhone users | Same table as the "next" topic | dropped: merged into "without sharing my exact location" so two posts do not compete |
| How do I make plans that don't get canceled? | Busy 22 to 35s | Smaller, sooner plans, with the evidence | dropped: merged into "How do I turn 'we should hang out' into a real plan?", since both answers are one small, specific plan |
| Is it weird to share your location with friends? | On the fence | Norms, consent and a script for saying no | dropped: merged into "How do I say no when a friend asks for my location?", which is more specific |

## Research notes, 2026-12-26

Leads for the writer, not evidence. Open every page again before citing it. "Titles only" means the page was not opened.

- Stop sharing: moved up. Several Apple Community thread titles ask whether the other person is notified (titles only). Apple's [personal safety guide](https://support.apple.com/guide/personal-safety/ips05ede4573/web) says people may notice you stopped, and that a Messages notification may appear on earlier systems. It also describes a Hide Location pause that ends the next day. Do not promise "nobody will know".
- Friends in a city: moved up. The [Alphr guide](https://www.alphr.com/find-friends-specific-city-facebook/) is from January 2023 and other results look older (titles only). Agents cannot sign in to Facebook, so take the steps from Facebook's help pages or leave them out.
- Short trip home: new. Readers put this to advice columns in [2017](https://www.sltrib.com/artsliving/2017/12/22/ask-ann-cannon-how-can-we-say-no-to-the-many-people-who-want-to-see-us-while-were-in-town-for-the-holidays/) and [2019](https://www.metromag.co.nz/society/society-society/dear-metro-how-do-i-avoid-over-committing-with-catch-ups-on-my-visit-home). Both answers are short opinion, with no plan or messages to copy. Write it for any time of year.
- Saying no: moved up. An [NZ Herald piece](https://nzherald.co.nz/lifestyle/location-sharing-is-making-us-miserable-its-time-to-say-no/JFFXAA3I3JHOHBI6AH6NYNKETQ) raises declining without accusing the other person. It relies on interviews, not survey data.
- Zenly: moved down. Results are mostly directories and a Life360 comparison page (titles only). [AlternativeTo](https://alternativeto.net/software/zenly) lists Zenly as discontinued and Bump as from the Zenly team; confirm with the makers' own pages.
- Find My approximate: new. Several Apple Community titles describe a circle or approximate location (titles only; the threads would not open).
- Friend in town: new but last. No result asked this exact question, so demand is unproven. Drop it if later research finds none.
- Not added: "how to make friends in a new city" (large publishers and Bumble fill the results, and it is about strangers) and an Instagram Map how-to (well covered by news sites; it belongs in the "next" table).
- App Store results for "friends in town" include Treetop, Reunite, Who's in town?, WhereAbouts and Dipity (titles only). Check their own listings for the "next" post.

## Weekly review, 2026-12-27

No Search Console or Bing export was available, so nothing here was ordered by clicks or impressions. The changes rest on reading the live posts and a spot check from one search tool. Leads, not evidence.

- Spot check: intownsocial.com did not appear for any of the 8 queries below. One post was a day old, so this says little about it. A search limited to our site returned only the homepage.
- Privacy post moved to first refresh: checked against FACTS.md, it has more wrong than the data-handling lines.
- Added "Which apps tell me when friends are nearby?": the results for the first query below are mostly App Store listings (ANEAR, WhosClose, Proximity Chat), with no current comparison in the titles. [ANEAR's listing](https://apps.apple.com/ca/app/anear/id6752025627) offers alerts when friends are nearby or in your city with no exact location, close to our own pitch. Demand is unmeasured. Drop it if a good current comparison turns up.
- "Stop sharing" stays next: the pages opened disagree. [Yahoo](https://www.yahoo.com/lifestyle/quietly-turn-off-iphone-location-140000569.html) says the text thread shows a note when you stop sharing with one person. [AirDroid](https://www.airdroid.com/location-tracking/stop-sharing-location-without-them-knowing/) says no notice is sent but the person may see it later. Neither gives system versions. Settling that is the angle.
- Zenly stays low: the results are still directories, and pages by rival apps such as Life360 and iSharing.
- Name clash: a 2008 Facebook app was also called InTown, and an unrelated "InTown: Local Matters" shows up in results. Write "InTown, the app that tells you when friends are nearby" on first mention.
- Nothing dropped: no topic has enough data to judge yet.
- Sameness: only one agent post exists, too few to judge. Do not reuse its shape (three options, comparison table, settings steps, copyable texts) in the next post by default.

## Weekly review, 2026-12-28

One day after the last review, and still no Search Console or Bing export, so nothing here is ordered by clicks or impressions. Leads, not evidence. Where this disagrees with older notes above, follow this section.

- Spot check, one search tool: intownsocial.com did not appear for any of the 8 queries below. A search limited to our site returned only the homepage. That does not show whether Google has indexed the posts.
- "Which apps tell me when friends are nearby?" is next. One search for a comparison of these apps found none, only pages about family trackers. Checked today: [ANEAR](https://apps.apple.com/us/app/anear/id6752025627) is free, iPhone only, and promises alerts without exact location. [WhosClose](https://apps.apple.com/de/app/whosclose/id6458876629) was updated this month on the German store, but its US link returned 404. The US link for Knowhere also returned 404. Confirm each app is available in the US before including it.
- Friends in a city: stays second. The results are mostly about meeting strangers, so a post about people you already know would stand apart.
- "Stop sharing" is on hold, so do not write another version. When it returns, start from [Apple's page](https://support.apple.com/en-us/HT212023): a search excerpt says a person is not notified when you stop sharing in Find My. The page was not opened.
- "Say no" moved below the texting topic so privacy posts are spread out. The search found no copyable replies, so the angle holds.
- Text a friend: large publishers fill the results for reconnecting with old friends. Only messages by situation, tied to a time and place, would add anything.
- Sameness: one agent post is live, too few to judge. "Which apps" is close to it in subject and could repeat its table. Lead with which app suits which reader.
- Nothing dropped: no topic has enough data to judge yet.

## Research notes, 2027-01-02

Leads for the writer, not evidence. Open every page again before citing it. No search volumes were seen, so demand is unmeasured.

- Order of the top two is unchanged: friends in a city, then the short trip home.
- Friends in a city: do not build it around a Facebook city filter. An [Adweek article](https://www.adweek.com/digital/facebook-removes-options-to-filter-friends-by-city-but-some-alternatives-exist/), with no date shown, says the friends page lost that filter. Other guides in the results say a city filter exists in search, and no Facebook help page turned up. Leave Facebook steps out unless its help pages confirm them. Lead with phone contacts and asking people directly.
- Short trip home: one search for how to tell several friends about one visit found only general group-planning tips. The angle holds.
- Text a friend: in a [2024 paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11332216/), Aknin and Sandstrom ran 7 studies. In the last one (194 people), 53% messaged an old friend after first spending 3 minutes messaging current friends or acquaintances, against 31% without that warm-up. It covered friends people wanted back in touch with, not ones they had fallen out with.
- Nearby right now: new. Searches for dropping by and last-minute invitations returned etiquette opinion, such as this [2024 article](https://www.odt.co.nz/lifestyle/magazine/it-okay-drop-unannounced), which splits on unannounced visits and gives no message to send. A [British Psychological Society summary](https://www.bps.org.uk/research-digest/feel-free-say-no) of work by Givi and Kirk says people overestimate how much a declined invitation bothers the person who asked. Read the original study first.
- "We should hang out": new, and takes in the canceled plans topic. General friendship guides fill the results (titles and excerpts only), so the post needs replies to copy, not tips.
- Walk instead of drinks: new. Results are mostly lists of alcohol-free ideas (titles and excerpts only). One is an opinion piece by someone who dislikes walk invitations, so cover that friend too.
- Friend in town: kept last. Advice columns have taken close versions of this question (titles and excerpts only), so the earlier reason to drop it no longer applies.
- "Say no" now follows two meetup topics, so privacy posts stay spread out.

## Queries to watch

The weekly review checks these for InTown and for who is being cited.

- app that tells you when friends are nearby
- see when friends are in town
- zenly alternatives
- location sharing app without exact location
- find friends in a city I'm visiting
- how to reconnect with old friends
- does Find My notify when you stop sharing location
- how to say no to sharing location with friends
