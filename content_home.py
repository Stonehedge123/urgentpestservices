# Homepage. body is filled with str.format(): only use the placeholders below,
# and never write literal curly braces in this text.

HOME = {
"title": "Emergency Pest Control Near You | Call (855) 573-2513",
"description": "Bed bugs, termites, rodents, roaches, wasps? Get connected to a licensed local exterminator in one free call. Same-day service in many areas. Free quotes.",
"faqs": [
("How much does an exterminator cost?", "A one-time general pest treatment usually costs $150 to $400. Bigger jobs cost more: termite treatment commonly runs $1,000 to $3,000 and whole-home bed bug heat treatment $1,000 to $3,000 or more. Ongoing quarterly plans are typically $100 to $300 per visit."),
("Can I get same-day pest control?", "Often, yes. Many local companies in our network offer same-day or next-day appointments, especially for urgent problems like stinging insects or rodents. Availability depends on your area and the time of day."),
("Is calling free?", "Yes. The call is free and there's no obligation. You only pay the pest control company if you choose to book service."),
("Who will I be talking to?", "We connect your call to an independent, licensed pest control company that serves your area. They give you advice, a quote and appointment options."),
("Are pest control treatments safe for kids and pets?", "Licensed technicians use products labeled for residential use and will tell you how long to keep kids and pets away from treated areas. Mention children, pets, pregnancy or allergies when you call."),
("What pests do you help with?", "Bed bugs, termites, mice, rats, cockroaches, ants, spiders, wasps and hornets, bees, fleas, ticks, mosquitoes, and most other common household pests."),
],
"body": """
<section class="hero">
  <h1>Pest Problem? Get a Local Exterminator on the Phone Now</h1>
  <p>One free call connects you with a licensed pest control pro near you for advice, a quote, or same-day service in many areas.</p>
  <a class="cta-btn" href="tel:{TEL}">&#128222; Call {PHONE}</a>
  <ul class="ticks"><li>Free, no-obligation quotes</li><li>Licensed local pros</li><li>Same-day service in many areas</li><li>Kid- and pet-conscious options</li></ul>
</section>

<div class="wrap">
<h2>How it works</h2>
<ol class="steps">
<li><b>1. Call {PHONE}</b>Tell us what you're seeing and your ZIP code. It takes under a minute.</li>
<li><b>2. Get connected</b>We route you to a licensed pest control company that serves your area and handles your pest.</li>
<li><b>3. Solve it</b>Get expert advice and a quote, and book service if it's right for you. No obligation.</li>
</ol>

<h2>What pest are you dealing with?</h2>
<ul class="cards">{PEST_CARDS}</ul>

{CTA}

<h2>Why calling a pro beats DIY</h2>
<div class="cols">
<div>
<p><strong>Store-bought sprays treat what you can see.</strong> Most pests (termites, bed bugs, roaches, ants, rodents) live hidden in walls, soil and furniture. Professionals find the source: the nest, the colony, the entry points.</p>
<p><strong>Some pests get worse with DIY.</strong> Foggers scatter bed bugs and roaches into new rooms. Sprays make some ant species split into more colonies. Sealing a yellowjacket nest can drive them indoors.</p>
</div>
<div>
<p><strong>Pros carry products and tools you can't buy</strong>: professional baits, non-repellent treatments, termiticides, heat equipment, and licensing to apply them safely.</p>
<p><strong>Most companies guarantee their work.</strong> If pests come back between scheduled visits, many will re-treat at no extra charge. Ask about it when you get your quote.</p>
</div>
</div>

<h2>What pest control costs</h2>
<table>
<tr><th>Service</th><th>Typical cost</th></tr>
<tr><td>One-time general pest treatment</td><td>$150 &ndash; $400</td></tr>
<tr><td>Quarterly pest control plan</td><td>$100 &ndash; $300 per visit</td></tr>
<tr><td>Termite treatment (whole house)</td><td>$1,000 &ndash; $3,000</td></tr>
<tr><td>Bed bug heat treatment (whole home)</td><td>$1,000 &ndash; $3,000+</td></tr>
<tr><td>Mouse or rat removal</td><td>$200 &ndash; $1,000, plus sealing</td></tr>
<tr><td>Wasp or hornet nest removal</td><td>$100 &ndash; $400</td></tr>
</table>
<p class="note">Typical national ranges. Your price depends on your area, home size and how severe the problem is.</p>
<div class="cols">
<div><h3>Cost guides</h3><ul>{COST_LINKS}</ul></div>
<div><h3>Found pests? Start here</h3><ul>{PROB_LINKS}</ul></div>
</div>

<h2>When it's urgent</h2>
<p>Some pest problems shouldn't wait until next week: a <a href="/pests/wasps-hornets/">wasp or yellowjacket nest</a> by a doorway, <a href="/pests/rats/">rats</a> or <a href="/pests/mice/">mice</a> in the kitchen, <a href="/pests/bed-bugs/">bed bugs</a> spreading between rooms, or <a href="/guides/termite-swarmers-in-house/">termite swarmers</a> inside the house. See <a href="/guides/emergency-pest-control/">what counts as a pest emergency</a>, then call {PHONE} to reach a local pro fast.</p>

{FAQ}

{CTA}
</div>
""",
}
