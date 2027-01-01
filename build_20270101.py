#!/usr/bin/env python3
"""2027-01-01 AdSense-override day 5: differentiate unit-converter cluster.
All figures computed exactly in Python before writing (2.2-shortcut error,
fraction-inch table, gas-mark oven table). Each page: distinct section +
2 distinct FAQs. FAQ schema updated only where it already exists (kg-to-lbs);
inches/celsius have none, matching the playbook (FAQ schema earns no snippet)."""
import json, re

PAGES = {
"kg-to-lbs": {
 "marker": "Where the 2.2 Shortcut Starts to Cost You",
 "section": """  <section class="block">
    <h2>Where the 2.2 Shortcut Starts to Cost You</h2>
    <p>Multiplying by 2.2 is the mental-math shortcut almost everyone uses, but the exact factor is 2.20462 — so the shortcut always reads low, and the gap grows with the weight. Worked out exactly:</p>
    <table>
      <tr><th>Weight</th><th>Exact (× 2.20462)</th><th>Shortcut (× 2.2)</th><th>Shortcut is short by</th></tr>
      <tr><td>1 kg</td><td>2.205 lb</td><td>2.20 lb</td><td>0.005 lb (about 2 g)</td></tr>
      <tr><td>10 kg</td><td>22.046 lb</td><td>22.00 lb</td><td>0.046 lb (about 21 g)</td></tr>
      <tr><td>23 kg (checked bag)</td><td>50.706 lb</td><td>50.60 lb</td><td>0.106 lb (about 48 g)</td></tr>
      <tr><td>70 kg (a person)</td><td>154.324 lb</td><td>154.00 lb</td><td>0.324 lb (about 147 g)</td></tr>
      <tr><td>100 kg</td><td>220.462 lb</td><td>220.00 lb</td><td>0.462 lb (about 210 g)</td></tr>
      <tr><td>1,000 kg (a tonne)</td><td>2,204.623 lb</td><td>2,200.00 lb</td><td>4.623 lb (about 2.1 kg)</td></tr>
    </table>
    <p>The checked-bag row is the one that bites in real life: many airlines set the limit at 50 lb, which is 22.68 kg — so a bag that weighs exactly 23 kg is already 0.71 lb over, even though "23 kilos is about 50 pounds" sounds safe. The shortcut hides almost half of that overage. For body weight the error is harmless (a third of a pound at 70 kg), but for shipping, freight or anything priced by the pound, use the converter above, which multiplies by the exact factor. Converting a length instead? See the <a href="/inches-to-cm-converter/">inches to cm converter</a>, or temperatures in the <a href="/celsius-to-fahrenheit-converter/">Celsius to Fahrenheit converter</a>.</p>
  </section>

""",
 "faqs": [
  ("How many pounds is a 23 kg checked bag?",
   "50.71 lb, which is over the 50 lb limit many airlines set. That limit is 22.68 kg, so a 23 kg bag is about 0.71 lb (roughly 320 g) too heavy. The 2.2 shortcut gives 50.6 lb and hides part of the overage, so use the exact conversion when a limit is involved."),
  ("How do I convert decimal pounds to pounds and ounces?",
   "Multiply the decimal part by 16. For example, 0.5 lb is 8 oz, 0.25 lb is 4 oz, and 0.1 lb is 1.6 oz. So 154.32 lb is 154 lb and about 5.2 oz (0.32 × 16 = 5.12, rounded)."),
 ]},
"inches-to-cm-converter": {
 "marker": "Fraction Inches in Millimetres: The Workshop Table",
 "section": """  <section class="block">
    <h2>Fraction Inches in Millimetres: The Workshop Table</h2>
    <p>Decimal inches convert cleanly, but American rulers, drill bits and screws are marked in fractions — and a fraction like 5/16 is where guessing goes wrong. Every common fraction, converted exactly (1 inch = 25.4 mm):</p>
    <table>
      <tr><th>Fraction</th><th>Millimetres</th><th>Centimetres</th><th>Decimal inches</th></tr>
      <tr><td>1/16 in</td><td>1.59 mm</td><td>0.16 cm</td><td>0.0625 in</td></tr>
      <tr><td>1/8 in</td><td>3.18 mm</td><td>0.32 cm</td><td>0.125 in</td></tr>
      <tr><td>3/16 in</td><td>4.76 mm</td><td>0.48 cm</td><td>0.1875 in</td></tr>
      <tr><td>1/4 in</td><td>6.35 mm</td><td>0.64 cm</td><td>0.25 in</td></tr>
      <tr><td>5/16 in</td><td>7.94 mm</td><td>0.79 cm</td><td>0.3125 in</td></tr>
      <tr><td>3/8 in</td><td>9.53 mm</td><td>0.95 cm</td><td>0.375 in</td></tr>
      <tr><td>1/2 in</td><td>12.70 mm</td><td>1.27 cm</td><td>0.5 in</td></tr>
      <tr><td>5/8 in</td><td>15.88 mm</td><td>1.59 cm</td><td>0.625 in</td></tr>
      <tr><td>3/4 in</td><td>19.05 mm</td><td>1.91 cm</td><td>0.75 in</td></tr>
      <tr><td>7/8 in</td><td>22.23 mm</td><td>2.22 cm</td><td>0.875 in</td></tr>
      <tr><td>1 in</td><td>25.40 mm</td><td>2.54 cm</td><td>1 in</td></tr>
    </table>
    <p>Two rows cause most workshop mistakes. A 1/4-inch bolt is 6.35 mm, not 6 mm — a 6 mm wrench will feel almost right and then round the corners. And 3/8 inch (9.53 mm) sits between the 9 mm and 10 mm sockets, closer to 10, which is why it is the size people reach for when a 10 mm socket is missing. Going the other way, the closest common fraction to a metric size is rarely exact: 6 mm is 0.236 in, nearest to 15/64 in (5.95 mm) — close enough for a clearance hole, not for a press fit. For weights and temperatures, see the <a href="/kg-to-lbs/">kg to lbs converter</a> and the <a href="/celsius-to-fahrenheit-converter/">Celsius to Fahrenheit converter</a>.</p>
  </section>

""",
 "faqs": [
  ("What is 3/8 inch in millimetres?",
   "9.53 mm (exactly 9.525 mm), or 0.95 cm. It sits between a 9 mm and a 10 mm socket, closer to 10 mm. The full fraction table on this page covers every common ruler and drill-bit fraction from 1/16 to 1 inch."),
  ("What is the closest fraction inch to 6 mm?",
   "15/64 inch, which is 5.95 mm — about 0.05 mm under. In decimal inches 6 mm is 0.236 in. A 1/4-inch (6.35 mm) bit or bolt is noticeably bigger than 6 mm, so do not treat them as the same size."),
 ]},
"celsius-to-fahrenheit-converter": {
 "marker": "Oven Temperatures and Gas Marks",
 "section": """  <section class="block">
    <h2>Oven Temperatures and Gas Marks: Why the Charts Disagree</h2>
    <p>Recipes give oven temperatures three ways — Celsius, Fahrenheit, and the British Gas Mark — and the charts never line up exactly, because oven settings are rounded to the nearest notch on the dial. Here is the standard chart next to the exact conversion, so you can see the rounding for yourself:</p>
    <table>
      <tr><th>Gas Mark</th><th>Celsius (chart)</th><th>Fahrenheit (chart)</th><th>Exact °F for that °C</th></tr>
      <tr><td>1</td><td>140 °C</td><td>275 °F</td><td>284 °F</td></tr>
      <tr><td>2</td><td>150 °C</td><td>300 °F</td><td>302 °F</td></tr>
      <tr><td>3</td><td>165 °C</td><td>325 °F</td><td>329 °F</td></tr>
      <tr><td>4</td><td>180 °C</td><td>350 °F</td><td>356 °F</td></tr>
      <tr><td>5</td><td>190 °C</td><td>375 °F</td><td>374 °F</td></tr>
      <tr><td>6</td><td>200 °C</td><td>400 °F</td><td>392 °F</td></tr>
      <tr><td>7</td><td>220 °C</td><td>425 °F</td><td>428 °F</td></tr>
      <tr><td>8</td><td>230 °C</td><td>450 °F</td><td>446 °F</td></tr>
      <tr><td>9</td><td>240 °C</td><td>475 °F</td><td>464 °F</td></tr>
    </table>
    <p>The gap is deliberate, not an error: Gas Mark 4 is defined as 180 °C, and American ovens mark that setting 350 °F even though 180 °C converts to exactly 356 °F. Baking tolerates a few degrees either way, so follow the chart value your oven dial actually has — set 350 °F for a Gas Mark 4 recipe rather than hunting for 356. The converter above always gives the exact mathematical value, which is what you want for weather, body temperature and science; for ovens, the chart row is the practical answer. Fan ovens usually run about 20 °C (roughly 35 °F as a difference) cooler than the chart value. Converting weights or lengths instead? See the <a href="/kg-to-lbs/">kg to lbs converter</a> and the <a href="/inches-to-cm-converter/">inches to cm converter</a>.</p>
  </section>

""",
 "faqs": [
  ("What is Gas Mark 4 in Fahrenheit?",
   "350 °F on the oven chart. Gas Mark 4 is 180 °C, which converts to exactly 356 °F, but American oven dials mark that setting 350 °F and recipes are written expecting the chart value, so set 350 °F."),
  ("What is 200 °C in Fahrenheit for an oven?",
   "Exactly 392 °F, but set your oven to 400 °F — that is the standard chart value for 200 °C (Gas Mark 6), and it is the setting recipes assume. The converter above gives the exact 392 °F for non-oven uses."),
 ]},
}

for slug, spec in PAGES.items():
    path = f"{slug}/index.html"
    s = open(path).read()
    if spec["marker"] in s:
        print(slug, "already applied, validating only")
    else:
        anchor = '  <section class="block">\n    <h2>Frequently Asked Questions</h2>'
        assert s.count(anchor) == 1, slug
        s = s.replace(anchor, spec["section"] + anchor)
        for q, a in spec["faqs"]:
            assert q not in s, (slug, q)
        idx = s.rfind('<div class="faq">')
        end = s.index('</div>', idx) + len('</div>')
        visible = "".join(f'\n    <div class="faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in spec["faqs"])
        s = s[:end] + visible + s[end:]
        if '"FAQPage"' in s:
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
    faq_blocks = [json.loads(b) for b in blocks if '"FAQPage"' in b]
    if faq_blocks:
        sch = [(e["name"], e["acceptedAnswer"]["text"]) for e in faq_blocks[0]["mainEntity"]]
        assert vis == sch, (slug, len(vis), len(sch))
    print(slug, "OK faqs:", len(vis), "bytes:", len(s.encode()))
print("ALL OK")
