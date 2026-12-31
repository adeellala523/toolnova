#!/usr/bin/env python3
"""2026-12-31 AdSense-override day 4: differentiate character-counter cluster.
All figures computed exactly in Python before writing (link budgets, hashtag
budgets, reading/speaking times). Each page: distinct section + 2 distinct FAQs."""
import json, re

PAGES = {
"twitter-character-counter": {
 "section": """  <section class="block">
    <h2>The Link Budget: What Each URL Really Leaves You</h2>
    <p>Because every link costs a flat 23 characters on X, the useful planning number is not 280 — it is what remains for your actual words once the links (and the space before each one) are paid for:</p>
    <table>
      <tr><th>Links in the post</th><th>Characters the links cost</th><th>Left for your words</th><th>Roughly how many words that is</th></tr>
      <tr><td>None</td><td>0</td><td>280</td><td>About 50 average words</td></tr>
      <tr><td>1 link</td><td>24 (23 + 1 space)</td><td>256</td><td>About 45 words</td></tr>
      <tr><td>2 links</td><td>48</td><td>232</td><td>About 41 words</td></tr>
      <tr><td>3 links</td><td>72</td><td>208</td><td>About 37 words</td></tr>
    </table>
    <p>Two practical consequences follow. First, a second link is never "free" just because it is short — it costs the same 24 characters as a 150-character tracking URL, so if two sources say the same thing, link one and spend the saved 24 characters on a stronger hook. Second, the same overhead logic applies to threads: numbering each part "1/ ", "2/ " costs 3 characters per post, so a 5-part thread spends 15 characters on numbering alone, and a 12-part thread spends 39 (parts 10 and up cost 4 each). That is why the thread splitter above breaks your draft at word boundaries with room reserved for the numbering — a part that measures exactly 280 before its "3/ " prefix would be rejected by X. Drafting a longer piece first? Count it in the <a href="/word-counter/">word counter</a>, then adapt it here; writing for Instagram instead, the budget works completely differently — see the <a href="/instagram-character-counter/">Instagram character counter</a>.</p>
  </section>

""",
 "faqs": [
  ("How many characters does a second link cost on X?",
   "The same as the first: 23 characters for the link plus 1 for the space before it, so 24 in total. One link leaves 256 characters for your words, two links leave 232, and three leave 208. Link length does not matter, because X wraps every URL into a 23-character t.co link."),
  ("Do thread numbers like 1/ count toward the 280 limit?",
   "Yes. The numbering is ordinary text, so '1/ ' costs 3 characters of that post's 280, and '10/ ' costs 4. A 5-part thread spends 15 characters on numbering in total. The thread splitter on this page reserves that room automatically so no part exceeds 280 once numbered."),
 ]},
"instagram-character-counter": {
 "section": """  <section class="block">
    <h2>The Hashtag Budget: How Much of Your Caption Tags Eat</h2>
    <p>Instagram allows 30 hashtags, but "allowed" is not "free" — every tag is caption text. Using a typical tag of 12 characters (the # plus 11 letters) with a space between tags, here is what a hashtag block actually costs against the 2,200-character caption limit:</p>
    <table>
      <tr><th>Hashtags</th><th>Characters the block uses</th><th>Share of the caption</th><th>Left for your words</th></tr>
      <tr><td>5</td><td>64</td><td>2.9%</td><td>2,134</td></tr>
      <tr><td>10</td><td>129</td><td>5.9%</td><td>2,069</td></tr>
      <tr><td>20</td><td>259</td><td>11.8%</td><td>1,939</td></tr>
      <tr><td>30 (the maximum)</td><td>389</td><td>17.7%</td><td>1,809</td></tr>
    </table>
    <p>The "left for your words" column also subtracts the blank line most people put before the hashtag block (2 line breaks). So a full 30-tag block quietly consumes nearly a fifth of your caption — fine for a short product post, but the reason long storytelling captions run out of room. The same invisible-cost logic applies to your bio: the 150-character limit includes line breaks, so a tidy 4-line bio has only 147 characters of visible text (3 breaks), and a 2-line bio has 149. Switch the counter above to Bio mode and the line breaks are counted exactly as Instagram counts them. Writing the same announcement for X as well? Its 280-character budget works on completely different rules — check it in the <a href="/twitter-character-counter/">X character counter</a>, or draft the long version in the <a href="/word-counter/">word counter</a> first.</p>
  </section>

""",
 "faqs": [
  ("How many characters do 30 hashtags use in an Instagram caption?",
   "With typical 12-character tags and a space between them, 30 hashtags use 389 characters, about 17.7% of the 2,200-character caption limit, leaving roughly 1,809 characters for your words after the blank line before the block. Longer tags cost more, so the counter above measures your actual caption rather than estimating."),
  ("Do line breaks count toward the 150-character Instagram bio limit?",
   "Yes. Each line break is a character, so a 4-line bio has 147 characters of visible text within the 150 limit, and a 2-line bio has 149. Bio mode in the counter above includes line breaks in the count, exactly as Instagram does."),
 ]},
"word-counter": {
 "section": """  <section class="block">
    <h2>Word Count to Time and Pages: The Conversion Table</h2>
    <p>Most word limits are really time or page limits in disguise — a 5-minute talk, a 2-page essay. This counter uses 200 words per minute for silent reading and 130 for speaking aloud, with the standard 250 words per double-spaced page (500 single-spaced). Worked through for the lengths people ask about most:</p>
    <table>
      <tr><th>Words</th><th>Reading time (200 wpm)</th><th>Speaking time (130 wpm)</th><th>Pages, double-spaced</th><th>Pages, single-spaced</th></tr>
      <tr><td>100</td><td>30 seconds</td><td>About 46 seconds</td><td>Under half a page</td><td>About a fifth of a page</td></tr>
      <tr><td>500</td><td>2.5 minutes</td><td>About 3.8 minutes</td><td>2 pages</td><td>1 page</td></tr>
      <tr><td>1,000</td><td>5 minutes</td><td>About 7.7 minutes</td><td>4 pages</td><td>2 pages</td></tr>
      <tr><td>2,500</td><td>12.5 minutes</td><td>About 19.2 minutes</td><td>10 pages</td><td>5 pages</td></tr>
      <tr><td>5,000</td><td>25 minutes</td><td>About 38.5 minutes</td><td>20 pages</td><td>10 pages</td></tr>
      <tr><td>10,000</td><td>50 minutes</td><td>About 76.9 minutes</td><td>40 pages</td><td>20 pages</td></tr>
    </table>
    <p>The gap between the two time columns is the one that catches presenters: a script that reads in 5 minutes takes about 7.7 minutes to say aloud, because speaking runs roughly a third slower than silent reading. If you are timing a talk, a voiceover or a video script, plan from the speaking column and leave headroom for pauses — most people speak slower under pressure, not faster. And when the finished text has to shrink into a social post, the limits change character entirely: X counts every link as 23 of its 280 characters (see the <a href="/twitter-character-counter/">X character counter</a>), while an Instagram caption gives you 2,200 characters but charges full price for hashtags (see the <a href="/instagram-character-counter/">Instagram character counter</a>).</p>
  </section>

""",
 "faqs": [
  ("How long does it take to speak 1,000 words aloud?",
   "About 7.7 minutes at a natural speaking pace of 130 words per minute. The same 1,000 words take about 5 minutes to read silently at 200 words per minute, which is why a script timed by reading it in your head usually runs long when presented. The counter above shows both estimates live as you type."),
  ("How many words is a 10-minute speech?",
   "About 1,300 words at 130 words per minute. For a 5-minute talk, plan on roughly 650 words, and for 20 minutes about 2,600. Leave headroom for pauses and audience reaction, since most speakers slow down when presenting."),
 ]},
}

for slug, spec in PAGES.items():
    path = f"{slug}/index.html"
    s = open(path).read()
    if any(m in s for m in ["The Link Budget", "The Hashtag Budget", "Word Count to Time and Pages"]):
        print(slug, "already applied, validating only")
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        for b in blocks: json.loads(b)
        vis = re.findall(r'<div class="faq"><h3>(.*?)</h3><p>(.*?)</p></div>', s, re.S)
        faq = [json.loads(b) for b in blocks if '"FAQPage"' in b][0]
        sch = [(e["name"], e["acceptedAnswer"]["text"]) for e in faq["mainEntity"]]
        assert vis == sch, (slug, len(vis), len(sch))
        print(slug, "OK faqs:", len(vis), "bytes:", len(s.encode()))
        continue
    anchor = '  <section class="block">\n    <h2>Frequently Asked Questions</h2>'
    assert s.count(anchor) == 1, slug
    s = s.replace(anchor, spec["section"] + anchor)
    for q, a in spec["faqs"]:
        assert q not in s, (slug, q)
    idx = s.rfind('<div class="faq">')
    end = s.index('</div>', idx) + len('</div>')
    visible = "".join(f'\n    <div class="faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in spec["faqs"])
    s = s[:end] + visible + s[end:]
    pos = max(s.rfind("\n ]\n}"), s.rfind("\n]\n}"))
    assert pos > 0, slug
    entries = "".join(
        ',\n{\n"@type": "Question",\n"name": %s,\n"acceptedAnswer": {"@type": "Answer","text": %s}\n}'
        % (json.dumps(q), json.dumps(a)) for q, a in spec["faqs"])
    s = s[:pos] + entries + s[pos:]
    open(path, "w").write(s)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    for b in blocks: json.loads(b)
    vis = re.findall(r'<div class="faq"><h3>(.*?)</h3><p>(.*?)</p></div>', s, re.S)
    faq = [json.loads(b) for b in blocks if '"FAQPage"' in b][0]
    sch = [(e["name"], e["acceptedAnswer"]["text"]) for e in faq["mainEntity"]]
    assert vis == sch, (slug, len(vis), len(sch))
    print(slug, "OK faqs:", len(vis), "bytes:", len(s.encode()))
print("ALL OK")
