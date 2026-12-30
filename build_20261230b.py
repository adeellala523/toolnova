#!/usr/bin/env python3
"""2026-12-30 evening: improve the 4 pages getting GSC impressions.
Percentage guide (376 imp), 16-char password (16), transparent QR (9), jpg-to-webp (5).
No new pages. All numbers computed/measured in Python before writing."""
import json, re

PAGES = {
"16-character-password-generator": {
 "section": """  <section class="block">
    <h2>Same 16 Characters, Very Different Strength: The Character Set Decides</h2>
    <p>Length alone does not set a password's strength — the size of the character set it is drawn from matters almost as much. Entropy is simply <strong>length × log2(character set size)</strong>, so three passwords that are all exactly 16 characters can be worlds apart:</p>
    <table>
      <tr><th>16 characters drawn from</th><th>Entropy</th><th>Possible combinations</th><th>Average time to crack at 1 trillion guesses/sec</th></tr>
      <tr><td>Lowercase only (26 letters)</td><td>75.2 bits</td><td>about 10^22.6</td><td>about 690 years</td></tr>
      <tr><td>Letters + digits (62 characters)</td><td>95.3 bits</td><td>about 10^28.7</td><td>about 755 million years</td></tr>
      <tr><td>All printable ASCII (94 characters)</td><td>104.9 bits</td><td>about 10^31.6</td><td>about 589 billion years</td></tr>
    </table>
    <p>Two honest readings of that table. First, even the weakest row — 16 random lowercase letters — is far beyond realistic guessing, which is why length beats cleverness: a long password you did not invent outperforms a short one full of symbols. Second, symbols still earn their place when a site allows them: widening the set from 62 to 94 characters multiplies the combinations by roughly 780, for free. This generator uses all four classes by default and guarantees at least one of each, so you get the bottom row unless a site's rules force you up the table. If a site bans symbols, keep all 16 characters from letters and digits (95.3 bits) rather than shortening — and if a site caps length below 16, use every character it allows. For passwords you must type from memory instead of storing, a passphrase from the <a href="/memorable-password-generator/">Memorable Password Generator</a> trades a little entropy for typeability; for everything else, generate here and save it in a password manager. The general <a href="/password-generator/">Password Generator</a> covers other lengths.</p>
  </section>

""",
 "faqs": [
  ("Is a 16-character lowercase-only password strong enough?",
   "Yes, if it is truly random. Sixteen random lowercase letters carry about 75.2 bits of entropy, which would take an offline rig testing 1 trillion guesses a second roughly 690 years on average to crack. Adding digits and symbols raises that to about 104.9 bits, so use the full character set when the site allows it, but never shorten the password to make room for symbols."),
  ("What if a website limits passwords to 16 characters or bans symbols?",
   "Use all 16 characters the site allows. If symbols are banned, 16 random letters and digits still give about 95.3 bits of entropy, far beyond realistic guessing. If the site allows fewer than 16 characters, use the maximum length with the widest character set it accepts, and protect that account with two-factor authentication."),
 ]},
"transparent-qr-code-generator": {
 "section": """  <section class="block">
    <h2>Will It Scan on Your Background? Contrast Numbers, Not Guesses</h2>
    <p>A transparent QR code hands the background decision to you, so the honest question is how much contrast the scanner actually gets. Contrast ratio runs from 1:1 (invisible) to 21:1 (black on white). We computed it for the backgrounds people most often put transparent codes on:</p>
    <table>
      <tr><th>Background behind the code</th><th>Black squares</th><th>White squares</th><th>Verdict</th></tr>
      <tr><td>White</td><td>21.0 : 1</td><td>1.0 : 1</td><td>Black — the reference case</td></tr>
      <tr><td>Gold / amber (#F5B81D)</td><td>11.8 : 1</td><td>1.8 : 1</td><td>Black scans easily; white fails</td></tr>
      <tr><td>Mid grey (#808080)</td><td>5.3 : 1</td><td>4.0 : 1</td><td>Black, and test before printing</td></tr>
      <tr><td>Red (#C81E1E)</td><td>3.7 : 1</td><td>5.7 : 1</td><td>White squares are the safer choice</td></tr>
      <tr><td>Dark navy (#082F5F)</td><td>1.6 : 1</td><td>13.3 : 1</td><td>White only, and see the warning below</td></tr>
    </table>
    <p>As a working rule, aim for a contrast ratio of at least about 4.5:1, and remember the quiet zone — the blank border around the code — is transparent too, so whatever sits behind it becomes part of the code. A photo background is the risky case: a busy area behind the quiet zone can break scanning even when the squares themselves have enough contrast, so place the code over a plain patch of the photo or add a soft light panel behind it in your design tool. Print size matters the same way: a typical code is 25 modules wide, 33 including the quiet zone, so printed 33 mm wide each module is exactly 1 mm — about the smallest most phone cameras resolve reliably at arm's length. At 50 mm the modules are 1.5 mm and scanning gets forgiving; at 25 mm they shrink to 0.76 mm and failures start. One warning the table cannot show: white squares on a dark background make an <strong>inverted</strong> code, and some scanner apps refuse inverted codes no matter how high the contrast is. On a dark design the safer route is a light panel or badge behind black squares, keeping the code in its normal dark-on-light form. Download the largest PNG, place it at 33 mm or wider, and test-scan the finished design — not the bare code — before printing a run. For a code with its own white background instead, use the standard <a href="/qr-code-generator/">QR Code Generator</a>.</p>
  </section>

""",
 "faqs": [
  ("Can I put a transparent QR code on a dark background?",
   "Carefully. Black squares on dark navy have a contrast ratio of only about 1.6:1 and will not scan. White squares on navy give about 13.3:1 contrast, but that makes an inverted code, which some scanner apps refuse to read. The safer design is a light panel behind black squares on the dark background. On light backgrounds such as white or gold, keep the squares black and aim for at least about 4.5:1 contrast."),
  ("What is the smallest size I can print a transparent QR code?",
   "About 33 mm wide is the practical floor for a typical code: it is 33 modules across including the quiet zone, so at 33 mm each module is 1 mm, roughly the smallest most phone cameras resolve at arm's length. Printing at 50 mm makes each module 1.5 mm and scanning much more forgiving. Always test-scan the finished design at its real size before printing."),
 ]},
"jpg-to-webp": {
 "section": """  <section class="block">
    <h2>Resize First, Then Convert: The Measured Difference</h2>
    <p>Converting format is only half the saving — the other half is not shipping pixels nobody sees. We measured both on the same real 4032 × 3024 photo (247 KB as supplied), converting to WebP at quality 80 and to JPG at quality 85 at five widths:</p>
    <table>
      <tr><th>Image width</th><th>WebP quality 80</th><th>JPG quality 85</th><th>WebP saving</th></tr>
      <tr><td>4032 px (original size)</td><td>37.1 KB</td><td>237.8 KB</td><td>84% smaller</td></tr>
      <tr><td>2048 px</td><td>9.0 KB</td><td>61.7 KB</td><td>85% smaller</td></tr>
      <tr><td>1600 px</td><td>5.5 KB</td><td>38.7 KB</td><td>86% smaller</td></tr>
      <tr><td>1200 px</td><td>3.3 KB</td><td>23.4 KB</td><td>86% smaller</td></tr>
      <tr><td>800 px</td><td>1.8 KB</td><td>11.8 KB</td><td>85% smaller</td></tr>
    </table>
    <p>Read the table down, not just across: dropping from the original 4032 px to 1600 px — still wider than almost any web page column — shrinks the WebP from 37.1 KB to 5.5 KB, a further 85% cut on top of the format saving. A phone photo displayed at 800 px wide on a blog needs the 1.8 KB file, not the 247 KB original; that is a 99% reduction with no visible difference at display size. The practical order is: decide the widest the image will ever be shown (twice that for retina screens), resize to that width with the <a href="/image-compressor/">Image Compressor</a> if needed, then convert here at quality 80. Conversion through the browser canvas also strips EXIF metadata — GPS location, camera model and capture date do not carry into the WebP — which is a privacy bonus for photos you publish, and one more reason to keep the untouched original JPG as your archive copy — conversion is for publishing, not for replacing the master. If the image needs transparency instead, start from PNG with <a href="/png-to-webp/">PNG to WebP</a>; if a site refuses WebP uploads, <a href="/webp-to-jpg/">WebP to JPG</a> converts back.</p>
  </section>

""",
 "faqs": [
  ("Should I resize a photo before converting it to WebP?",
   "Yes, if it will be displayed smaller than its original size. In our measured test, a 4032-pixel photo converted to WebP quality 80 was 37.1 KB, but resized to 1600 pixels first it was 5.5 KB, and at 800 pixels only 1.8 KB, with no visible difference at display size. Resize to about twice the display width for retina screens, then convert, and keep the original JPG as your archive."),
  ("How much smaller is WebP than JPG at the same size?",
   "In our measured test on a real 4032x3024 photo, WebP at quality 80 was 84-86% smaller than JPG at quality 85 at every width tested, from 37.1 KB versus 237.8 KB at full size down to 1.8 KB versus 11.8 KB at 800 pixels wide. Exact savings vary with the photo, but WebP at quality 80 typically looks the same as JPG at quality 85-90 while using a fraction of the bytes."),
 ]},
}

for slug, spec in PAGES.items():
    path = f"{slug}/index.html"
    s = open(path).read()
    anchor = '  <section class="block">\n    <h2>Frequently Asked Questions</h2>'
    assert s.count(anchor) == 1, slug
    assert spec["section"].split("<h2>")[1].split("</h2>")[0] not in s, slug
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

# --- Percentage guide (different FAQ markup: <p><strong>Q</strong><br>A</p>) ---
path = "guides/how-to-calculate-percentage-increase/index.html"
s = open(path).read()
assert "The Multiplier Shortcut" not in s
section = """    <h2>The Multiplier Shortcut: Increasing a Number by a Percent</h2>
    <p>Half the people searching for this formula actually want the opposite direction: not "what percent is the increase?" but "what do I get if I increase this number by X percent?" That is a multiplication, not a division. Convert the percent to a multiplier by adding it to 100% and dropping the percent sign: a 40% increase means multiply by 1.40, a 12.5% increase by 1.125, a 5% increase by 1.05.</p>
    <div class="example">
    <p><strong>Increase 75 by 40%:</strong> 75 × 1.40 = <strong>105</strong>. Check with the main formula: (105 − 75) ÷ 75 × 100 = 40%. ✓</p>
    <p><strong>Increase $1,200 by 12.5%:</strong> 1,200 × 1.125 = <strong>$1,350</strong> — the rent example above, run forwards.</p>
    <p><strong>Increase 2.4 million by 12.5%:</strong> 2.4 × 1.125 = <strong>2.7 million</strong>.</p>
    </div>
    <p>The multiplier also makes successive changes easy, because multipliers multiply: up 10% then up 10% again is 1.10 × 1.10 = 1.21, and up 20% then down 20% is 1.20 × 0.80 = 0.96. Whenever a problem says "increased by", reach for the multiplier; whenever it asks "by what percent", reach for the division formula.</p>

    <h2>Percentage Increase vs Percentage Difference</h2>
    <p>These sound identical and are not. <strong>Percentage increase</strong> needs a starting point: from 60 to 75 is a 25% increase, because (75 − 60) ÷ 60 = 0.25. <strong>Percentage difference</strong> compares two numbers when neither is the "before": it divides the gap by the average of the two, so 60 and 75 differ by 15 ÷ 67.5 = about 22.2%. Use increase when one value came first (a price, a salary, a population last year); use difference when comparing two measurements side by side (two scales, two lab results, two quotes). Mixing them up is how a 25% rise gets reported as 22% — both numbers are "correct", but only one answers the question that was asked. A test score rising from 72 to 90, for instance, is a 25% increase ((90 − 72) ÷ 72), not 18% and not 22.2%.</p>

    <h2>In Excel and Google Sheets</h2>
    <p>The spreadsheet version is the same formula with cell references. Old value in A2, new value in B2:</p>
    <div class="example">
    <p><strong>Percentage increase:</strong> <code>=(B2-A2)/A2</code> then format the cell as a percentage — 50000 to 55000 shows 10%.</p>
    <p><strong>Increase a value by 15%:</strong> <code>=A2*1.15</code> — the multiplier method, no percentage formatting needed.</p>
    <p><strong>Original before a 20% rise:</strong> <code>=B2/1.2</code> — divide, don't subtract.</p>
    </div>
    <p>The common spreadsheet trap is formatting: if the cell is formatted as a number instead of a percentage, 10% displays as 0.1 and looks like a tenth of a percent. The value is right; only the display is wrong. Our guide to <a href="../how-to-remove-duplicates-in-google-sheets/">removing duplicates in Google Sheets</a> covers the other spreadsheet chore people usually pair with this one.</p>

"""
anchor = "    <h2>Frequently Asked Questions</h2>"
assert s.count(anchor) == 1
s = s.replace(anchor, section + anchor)
faqs = [
 ("How do you increase a number by a percentage?",
  "Multiply by 1 plus the percentage as a decimal. To increase 75 by 40%, multiply 75 x 1.40 = 105. To increase a value by 12.5%, multiply by 1.125. The multiplier method is the forward direction of the percentage increase formula, and checking 105 against 75 with ((105 - 75) / 75) x 100 gives back exactly 40%."),
 ("What is the difference between percentage increase and percentage difference?",
  "Percentage increase measures change from a starting value: from 60 to 75 is a 25% increase, because (75 - 60) / 60 = 0.25. Percentage difference compares two values with no starting point, dividing the gap by their average: 60 and 75 differ by 15 / 67.5, about 22.2%. Use increase when one value came first, difference when comparing two measurements side by side."),
 ("What is a 25% increase of 72?",
  "90. Multiply 72 by 1.25 to get 90, and checking with the formula, (90 - 72) / 72 x 100 = 25%. The same method works for any starting number: multiply by 1 plus the percentage as a decimal."),
]
# visible FAQs: insert after last visible FAQ paragraph (reverse increase)
marker = "because the 20% was calculated on the original $100, not on $120.</p>"
assert s.count(marker) == 1
visible = "".join(f"\n    <p><strong>{q}</strong><br>{a}</p>" for q, a in faqs)
s = s.replace(marker, marker + visible)
# schema: FAQPage is single-line JSON; insert before its closing ]}
faq_start = s.index('"@type":"FAQPage"')
faq_end = s.index("</script>", faq_start)
chunk = s[faq_start:faq_end]
assert chunk.rstrip().endswith("]}")
entries = "".join(
    ',{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'
    % (json.dumps(q), json.dumps(a)) for q, a in faqs)
new_chunk = chunk.rstrip()[:-2] + entries + "]}\n"
s = s[:faq_start] + new_chunk + s[faq_end:]
# title/meta refresh for click intent + dateModified
s = s.replace(
 "<title>How to Calculate Percentage Increase Between Two Numbers | ToolNova Guides</title>",
 "<title>How to Calculate Percentage Increase (Formula + Examples) | ToolNova</title>")
s = s.replace('"datePublished":"2026-11-07"',
              '"datePublished":"2026-11-07","dateModified":"2026-12-30"')
s = s.replace("ToolNova Guides · 6 minute read",
              "ToolNova Guides · Updated 30 December 2026 · 8 minute read")
open(path, "w").write(s)
blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
for b in blocks: json.loads(b)
faq = [json.loads(b) for b in blocks if '"FAQPage"' in b][0]
print("guide OK faqs:", len(faq["mainEntity"]), "bytes:", len(s.encode()))
print("ALL OK")
