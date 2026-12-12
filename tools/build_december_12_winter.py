"""Build the three 12 December 2026 winter guides: fir balsam perfume, inglenooks and leather gloves.

Images were generated with ChatGPT (Codex CLI) as natural-light still lifes and
reviewed one by one before use. Amazon links are direct product pages found on
amazon.com on 12 December 2026; the owner supplied the by.foro Associates
short links in AFFILIATE_LINKS.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from PIL import Image

import build_august_two_features as base
from build_september_25_guides import make_body

ROOT = Path(__file__).resolve().parents[1]
GEN = Path(r"C:\Users\filip\.codex\generated_images")
DATE = "2026-12-12"
base.PUBLISHED, base.PUBLISHED_LABEL, base.PUBLISHED_ISO = DATE, "12 December 2026", DATE + "T12:00:00+01:00"

AFFILIATE_LINKS = {
    "demeter-christmas-tree": "https://link.amazon/B0dm0o1DA",
    "demeter-fraser-fir": "https://link.amazon/B06ncdxJG",
    "af-fierce": "https://link.amazon/B08l2Vgsr",
    "byredo-gypsy-water": "https://link.amazon/B05Z8LIOO",
    "margiela-by-the-fireplace": "https://link.amazon/B00Iy5hs1",
    "thymes-frasier-fir-room-spray": "https://link.amazon/B09HW0bDF",
    "fratelli-orsini-isabella": "https://link.amazon/B049vyWm8",
    "harssidanzar-gl006": "https://link.amazon/B05Yf7fMp",
    "isotoner-smartouch-stretch": "https://link.amazon/B0ca0RtB8",
    "fratelli-orsini-leonora": "https://link.amazon/B05Zh5GFN",
    "warmen-opera-long": "https://link.amazon/B0ba5RIuj",
    "bick-4-conditioner": "https://link.amazon/B0cw0JW6s",
}

# Official brand product photographs (key -> article image folder, credit). Files live in
# /assets/images/blogs/<folder>/products/<key>.webp|.jpg as 640 px squares. Products without an
# official photo use the Amazon listing photo the owner supplied; never a generated image.
PRODUCT_IMAGES: dict[str, tuple[str, str]] = {
    "demeter-christmas-tree": ("beauty/fir-balsam-perfume-guide", "Demeter Fragrance Library"),
    "demeter-fraser-fir": ("beauty/fir-balsam-perfume-guide", "Demeter Fragrance Library"),
    "byredo-gypsy-water": ("beauty/fir-balsam-perfume-guide", "Byredo"),
    "thymes-frasier-fir-room-spray": ("beauty/fir-balsam-perfume-guide", "Thymes"),
    "fratelli-orsini-isabella": ("fashion/how-to-wear-leather-gloves", "Fratelli Orsini"),
    "fratelli-orsini-leonora": ("fashion/how-to-wear-leather-gloves", "Fratelli Orsini"),
    "bick-4-conditioner": ("fashion/how-to-wear-leather-gloves", "Bickmore"),
    "af-fierce": ("beauty/fir-balsam-perfume-guide", "Amazon"),
    "margiela-by-the-fireplace": ("beauty/fir-balsam-perfume-guide", "Amazon"),
    "harssidanzar-gl006": ("fashion/how-to-wear-leather-gloves", "Amazon"),
    "isotoner-smartouch-stretch": ("fashion/how-to-wear-leather-gloves", "Amazon"),
    "warmen-opera-long": ("fashion/how-to-wear-leather-gloves", "Amazon"),
}


DISCLOSURE = (
    '<p class="affiliate-note">This guide contains Amazon links. If you buy through them, by.foro may earn a small '
    'commission at no extra cost to you. As an Amazon Associate I earn from qualifying purchases. '
    '<a href="/affiliate-disclosure/">How we choose products</a>.</p>'
)


def shop(items: list[tuple[str, str, str, str, str]]) -> str:
    """Render product cards: (label, product name, why it is here, best for, product key)."""
    cards = []
    for label, name, why, best, key in items:
        media = ""
        if key in PRODUCT_IMAGES:
            folder, credit = PRODUCT_IMAGES[key]
            root = f"/assets/images/blogs/{folder}/products/{key}"
            media = (f'<figure class="shop-item__media"><picture><source type="image/webp" srcset="{root}.webp">'
                     f'<img src="{root}.jpg" width="640" height="640" loading="lazy" decoding="async" '
                     f'alt="{html.escape(name)} product photo"></picture>'
                     f'<figcaption>Image: {html.escape(credit)}</figcaption></figure>')
        cards.append(
            f'<div class="shop-item{" shop-item--media" if media else ""}">{media}<div class="shop-item__text">'
            f'<p class="shop-item__label">{label}</p><h3>{name}</h3><p>{why}</p>'
            f'<p class="shop-item__fit"><strong>Best for:</strong> {best}</p>'
            f'<a class="shop-item__link" href="{AFFILIATE_LINKS[key]}" target="_blank" rel="sponsored nofollow noopener">'
            f'Check price on Amazon</a></div></div>'
        )
    return '<div class="shop-list">' + "".join(cards) + "</div>"


def end_note() -> str:
    return ('<div class="article-end"><span>End</span><p>Published by by.foro Editorial on 12 December 2026. '
            'For corrections, contact <a href="mailto:hello@byforo.com">hello@byforo.com</a>.</p></div>')


IMAGE_NOTE = ("The large scene images are natural-light still lifes created for by.foro with an image generator; "
              "they show no specific product. Product photos in the shopping cards are real photos of each product from the brand or the "
              "Amazon listing, credited under each one.")

# ---------------------------------------------------------------- fir balsam perfume

FIR_PRODUCTS = shop([
    ("The literal tree", "DEMETER Christmas Tree Cologne Spray, 1 oz",
     "Demeter describes it as a bright green evergreen, and that is exactly how it wears: freshly cut branches, "
     "sap and a little cold air. It is a light cologne, so it fades faster than a perfume oil or eau de parfum, "
     "but the small bottle makes it an easy, low-risk way to find out whether you enjoy wearing the note at all.",
     "testing the idea, layering under vanilla or musk, December weekends", "demeter-christmas-tree"),
    ("Cleaner needles", "DEMETER Fraser Fir Cologne Spray",
     "Where Christmas Tree leans sappy, Fraser Fir is the cooler, more needle-led version. It is simple by design, "
     "which makes it useful as a layering scent: one spray adds a green, wintry edge to a perfume you already own.",
     "people who want fir without sweetness, layering", "demeter-fraser-fir"),
    ("Fir in a classic", "Abercrombie & Fitch Fierce Eau de Cologne",
     "Fierce has been around since 2002 and fir sits in its opening alongside cardamom, lemon and orange, before "
     "the scent settles into musk, vetiver and oakmoss. It is sold as a men's fragrance, but anyone who likes "
     "crisp, clean woods can wear it. Think of it as fir in a white shirt.",
     "everyday wear, the office, a familiar starting point", "af-fierce"),
    ("Soft forest", "Byredo Gypsy Water Eau de Parfum",
     "Strictly speaking this is pine needles and juniper rather than fir, wrapped in incense, amber, vanilla and "
     "sandalwood. That softness is the point. It smells like a walk through a forest that ends somewhere warm, "
     "and it is the most polished bottle on this list.",
     "a signature winter scent, gifting, people who find fir too sharp", "byredo-gypsy-water"),
    ("Fireside, not forest", "Maison Margiela Replica By the Fireplace Eau de Toilette",
     "No fir here. Instead you get clove, chestnut, juniper, guaiac wood, vanilla and Peru balsam. It is included "
     "because many people searching for a Christmas tree perfume are really after the whole winter evening, and "
     "this is the bottle that gets closest to it.",
     "cold evenings, anyone who wants smoke and sweetness more than greenery", "margiela-by-the-fireplace"),
    ("For the room", "Thymes Frasier Fir Tree and Room Spray, 3.75 oz",
     "Thymes builds its Frasier Fir scent from Siberian fir needles, cedarwood and sandalwood. This is a home "
     "spray, not a skin fragrance, so keep it for curtains, the hallway or an artificial tree. Used that way, it "
     "lets you wear something softer on skin while the house smells of the forest.",
     "scenting the home, artificial trees, guests arriving", "thymes-frasier-fir-room-spray"),
])

FIR_BODY = f"""
<p class="article-opening">Fir balsam perfume smells green, resinous and slightly sweet, like a freshly cut Christmas tree brought into a warm room. The needles give a cool, almost citrus brightness at the start. The resin underneath is softer and sticky, closer to honey or jam than to turpentine. Good fir perfumes keep both sides in balance, so the scent feels like the tree rather than a pine air freshener.</p>
<p>The note has a seasonal reputation, but it is more versatile than the novelty candles suggest. Fir can be fresh enough for a winter morning, smoky enough for an evening by the fire and soft enough to sit quietly under a wool coat. The difference comes down to what it is paired with and how much you wear.</p>
{DISCLOSURE}
<div class="summary-box" id="answer"><p class="kicker">The short answer</p><h2>Look for needles and resin together</h2><p>For a realistic Christmas tree perfume, choose a fir scent that pairs green needles with a resinous, balsamic base. Try a simple fir cologne first to see whether you enjoy the note. If you want something more wearable every day, look for fir softened with woods, musk, vanilla or incense. Keep room sprays and essential oils off your skin.</p></div>
<section id="smell"><h2>What does fir balsam smell like?</h2><p>Balsam fir, <em>Abies balsamea</em>, is the North American tree many people picture when they think of a real Christmas tree. Crush one of its flat needles and you get a clean, cool, green smell with a hint of lemon peel. Touch the bark where resin has collected and the smell turns rounder: sweet, sticky and gently balsamic.</p><p>Perfumers use both sides. The fresh, needle-like part tends to appear early, bringing lift and brightness. The resin gives the note body and stays longer on skin. The French perfume guide Tendance Parfums describes balsam fir as woody, resinous and lightly balsamic, and notes that it most often sits in the heart of a composition rather than only in the opening.</p><p>On skin, a fir scent usually moves through three stages. The first few minutes are the sharpest and greenest. After half an hour the scent turns smoother and warmer. Hours later, what remains is soft wood and resin, often with whatever musk, amber or vanilla the perfumer used as a base. If you only smell a fir perfume on a paper strip, you miss most of that journey.</p><p>The note is also more common than you might think. Parfumo's database lists several hundred perfumes containing balsam fir, from niche forest scents to mainstream colognes where fir is one note among many.</p></section>
<section id="fir-vs-pine"><h2>Fir, pine, spruce, cypress and juniper are not the same</h2><p>Perfume descriptions often use these words loosely, and shopping gets much easier once you know the difference. All of them smell coniferous, but each leans in a different direction.</p><div class="article-table-wrap" role="region" aria-label="Conifer notes in perfume compared" tabindex="0"><table class="article-visual-table"><thead><tr><th>Note</th><th>How it smells</th><th>Choose it if you want</th></tr></thead><tbody><tr><td>Fir and fir balsam</td><td>Green needles over a soft, sweet, resinous base</td><td>The classic real Christmas tree</td></tr><tr><td>Pine</td><td>Drier, sharper and more airy, sometimes close to clean laundry</td><td>Fresh outdoor air rather than sweetness</td></tr><tr><td>Spruce</td><td>Bright and slightly citrus, with a cool edge</td><td>A crisp winter morning</td></tr><tr><td>Cypress</td><td>Dry, woody and a little smoky</td><td>Something elegant and less festive</td></tr><tr><td>Juniper</td><td>Gin-like berries with a peppery green side</td><td>Freshness with a bit of spice</td></tr></tbody></table></div><p>If a fragrance smells too much like a cleaning product to you, the problem is usually a sharp pine accord with nothing soft underneath. A true fir balsam perfume should have warmth in the base. If it smells like a forest walk but not like Christmas, you may be wearing cypress or juniper, which can be a happy accident if you want the scent to last past January.</p></section>
<section id="perfumes"><h2>Six fir and forest perfumes worth trying</h2><p>These are arranged from the most literal to the most interpreted. Four put fir or fir-adjacent notes front and centre. Two are close relatives, included because they solve the problem many people actually have: wanting to smell like winter without smelling like a decoration. We list notes as the brands and retailers publish them, and we recommend sampling before committing to a full bottle.</p>{FIR_PRODUCTS}<p>Buying fragrance on Amazon is convenient, but check the seller before you order. Choose listings sold by the brand or shipped and sold by Amazon where possible, check that the box arrives sealed and compare the bottle with the brand's own photographs. If something looks or smells wrong, return it. For a broader approach to building a collection without wasted bottles, see our guide to <a href="/blogs/beauty/niche-perfume-collection/">building a niche perfume collection</a>.</p></section>
<section id="wear"><h2>How to wear fir without smelling like a candle</h2><p>The fastest way to make a fir scent feel festive in the wrong way is to overdo it. Coniferous notes travel well in cold air, and two or three sprays of a strong fir can fill a lift or a small office. Start with one spray on the chest or the back of the neck, under clothing, and add more only after you have worn it for a full day.</p><p>Think about texture, too. Fir looks and feels right with wool, flannel, suede, cable knits and leather. It can feel oddly loud with a silk camisole in a heated restaurant. Matching the scent to the weight of your clothes is a simple trick that makes it read as considered rather than seasonal.</p><p>Avoid stacking it with other strongly scented products. A peppermint body wash, a cinnamon hand cream and a fir perfume together start to smell like a gift shop. If you want a fuller winter effect, let one product carry it. Unscented moisturiser underneath helps the fir last longer without adding another smell.</p><p>Finally, give the note a job. In the morning, fir can feel bracing and clean. In the evening, a resin-rich fir or a smoky fireside scent works better. If you already think about perfume this way, our guide to <a href="/blogs/beauty/perfume-wardrobe-by-mood/">building a perfume wardrobe by mood</a> shows how to slot a winter scent into it.</p></section>
<section id="layering"><h2>Easy layering ideas for fir balsam</h2><p>Simple single-note fir colognes are made for layering. Apply the deeper scent first, let it settle for a minute, then add the fir on top or on a different spot. Test combinations on skin at home before wearing them out.</p><div class="article-table-wrap" role="region" aria-label="Fir perfume layering ideas" tabindex="0"><table class="article-visual-table"><thead><tr><th>Pair fir with</th><th>The effect</th><th>When it works</th></tr></thead><tbody><tr><td>Vanilla</td><td>Softens the needles into something cosy and sweet</td><td>Evenings, cold weekends</td></tr><tr><td>Clean musk</td><td>Makes fir feel close to skin and modern</td><td>Office days</td></tr><tr><td>Citrus</td><td>Brings out the bright, sparkling side of the needles</td><td>Crisp mornings, walks</td></tr><tr><td>Rose</td><td>An unexpected, romantic contrast between garden and forest</td><td>Dinners, parties</td></tr><tr><td>Incense or smoke</td><td>Turns fir into a fireside or cathedral scent</td><td>Late evenings, Christmas Eve</td></tr><tr><td>Violet leaf</td><td>Adds a cool, cucumber-like greenness</td><td>Grey days when you want freshness</td></tr></tbody></table></div><p>If the violet pairing sounds appealing, our <a href="/blogs/beauty/violet-leaf-perfume-guide/">violet leaf perfume guide</a> explains that note in detail. For another unusual green, the <a href="/blogs/beauty/tomato-leaf-perfume-guide/">tomato leaf perfume guide</a> shows how a single sharp note can be made wearable.</p></section>
<section id="choose"><h2>How to choose the right fir perfume for you</h2><h3>Decide how literal you want it to be</h3><p>Some people want the exact smell of the tree in the living room. Others want a hint of forest inside a polished perfume. A single-note cologne gives you the first. A designer or niche fragrance with fir among other notes gives you the second. Neither is better, but knowing which you want saves a lot of sampling.</p><h3>Check the concentration</h3><p>Colognes and eaux de toilette are lighter and usually fade sooner. Eaux de parfum tend to last longer and sit closer to the skin. A light fir cologne can be reapplied in the afternoon, which some people prefer, because the brightest, most realistic part of the note is the opening.</p><h3>Sample in the right conditions</h3><p>Fir behaves differently in cold air and in a heated shop. If you can, wear a sample outside on a cold day as well as indoors. Our <a href="/blogs/beauty/skin-scent-perfume-guide/">skin scent guide</a> explains why projection and longevity can feel different from one setting to the next.</p><h3>Think beyond December</h3><p>A fir perfume that only feels right on Christmas Day is an expensive decoration. If you plan to buy a full bottle, choose one you would happily wear in January and February too. Softer, woodier fir blends usually pass this test more easily than the most literal tree scents.</p></section>
<section id="safety"><h2>Room sprays, essential oils and skin</h2><p>It is tempting to dab a little fir essential oil or room spray on your wrist when a perfume runs out. Don't. Room sprays are formulated for fabrics and air, not skin, and undiluted essential oils can irritate skin. Use home fragrance for the home and perfume for the body.</p><p>Even fine fragrance is not automatically gentle. Stop using any product that causes redness, itching or swelling, and speak to a clinician if you know you react to fragrance. Store perfume away from radiators, sunny windowsills and steamy bathrooms, because heat and light can change the scent over time. A drawer or a cool shelf is a better home for a bottle than the dressing table in front of the window.</p></section>
<section class="article-faq"><h2>Fir balsam perfume questions</h2><h3>Is there a perfume that smells exactly like a Christmas tree?</h3><p>Single-note colognes such as Demeter Christmas Tree come closest to the literal smell of a cut tree. For a more refined version, look for perfumes that pair fir needles with resin, woods or incense.</p><h3>Is fir balsam the same as pine?</h3><p>No. Fir balsam is greener and sweeter, with a sticky, resinous warmth. Pine is usually drier and sharper. Many perfumes use the words loosely, so read the full list of notes.</p><h3>Can women wear fir perfumes marketed to men?</h3><p>Yes. Fragrance has no gender. Many fir scents are sold as men's colognes simply because woody notes have traditionally been marketed that way. Wear what you enjoy.</p><h3>How long does fir perfume last?</h3><p>It depends on the concentration and the base. Light colognes may fade within a few hours, while fir blended with resins, woods and musk can last much longer. Moisturised skin helps any fragrance last longer.</p><h3>Can you wear fir perfume outside the holidays?</h3><p>Yes, especially softer blends with woods, musk or incense. They suit the whole of winter and cool spring days. The most literal tree scents feel most at home in December.</p><h3>What smells good with fir?</h3><p>Vanilla, clean musk, citrus, rose, incense and violet leaf all pair well with fir. Vanilla and incense make it cosier, while citrus and violet leaf keep it fresh.</p></section>
<section class="source-note"><h2>Sources and image note</h2><p>Note descriptions were checked against published brand and retailer information, including the <a href="https://www.tendance-parfums.com/en/parfum/notes/sapin-baumier" target="_blank" rel="noopener noreferrer">Tendance Parfums balsam fir note guide</a>, the <a href="https://www.parfumo.com/Fragrance_Notes/balsam-fir" target="_blank" rel="noopener noreferrer">Parfumo balsam fir database</a> and <a href="https://thymes.com/collections/frasier-fir" target="_blank" rel="noopener noreferrer">Thymes' Frasier Fir collection</a>. Product availability and prices change, so check the listing before buying. {IMAGE_NOTE} As an Amazon Associate I earn from qualifying purchases.</p></section>
{end_note()}
"""

# ---------------------------------------------------------------- inglenook

INGLENOOK_BODY = f"""
<p class="article-opening">An inglenook is a recess built around a fireplace, usually with seats on one or both sides, so people can sit close to the fire inside a smaller, sheltered space. In a modern home, the best inglenook ideas keep that sense of enclosure: a built-in bench beside a wood stove, a lower ceiling or beam, a lamp for reading and storage for logs. Plan the seating, the heat and the safety rules together from the start.</p>
<p>The inglenook is one of the oldest cosy corners in the house, and it is having a quiet revival. As open-plan living has made rooms bigger and brighter, many people have started to miss the feeling of a small place to retreat to. A fireside nook gives you that without adding a wall.</p>
<div class="summary-box" id="answer"><p class="kicker">The short answer</p><h2>Build the room around the fire, not just the fire</h2><p>Choose a layout that fits your chimney: two facing benches for a classic recess, a single bench beside a chimney breast for a smaller room, or a booth with a table for everyday use. Size the seats for real sitting, keep every material near the stove within the manufacturer's safety clearances and use a qualified installer for any new stove or flue.</p></div>
<section id="what-is"><h2>What is an inglenook?</h2><p>The word joins <em>ingle</em>, an old Scots word for a fire on the hearth, with <em>nook</em>, a small corner. In older British houses, inglenooks grew out of very wide hearths that were once used for cooking as well as heating. The fire sat inside a deep opening under a heavy beam, and the space either side became the warmest seat in the house.</p><p>The form was revived in the late nineteenth and early twentieth centuries by Arts and Crafts architects, who liked the way an inglenook gave a large room a smaller, more human heart. Their versions were often lined with timber, fitted with built-in benches and lit by little windows. That is the version most people picture today, and it adapts surprisingly well to contemporary houses.</p><p>Today the term is used more loosely. Estate agents may call any large fireplace opening an inglenook, while designers often use it for any built-in seat beside a fire. For this guide, an inglenook means a fireplace with seating built into the same recess or directly beside it.</p></section>
<section id="why"><h2>Why an inglenook feels so good to sit in</h2><p>An inglenook combines three things people instinctively like: warmth, shelter and a view out. Sitting with your back to a solid wall, under a lower ceiling, with the room in front of you feels protected without feeling shut away. That is why the same idea works in a <a href="/blogs/home/reading-nook-ideas/">reading nook</a> or a <a href="/blogs/home/built-in-window-seat-ideas/">built-in window seat</a>.</p><p>It also solves a practical problem in large rooms. A sofa floating in front of a fireplace never quite feels anchored. Built-in seating attached to the chimney turns the fire into a destination, a place you go to rather than something you look at from across the room.</p></section>
<section id="layouts"><h2>Five inglenook layouts for modern homes</h2><h3>1. The classic recess with two benches</h3><p>A stove sits in the middle of a deep opening, with a bench on each side facing in. This works best where there is already a large chimney breast or where you are building new and can plan a generous recess. It is the most atmospheric option and the one that needs the most space and the most careful attention to heat.</p><h3>2. One bench beside the chimney breast</h3><p>Many houses have alcoves on either side of a chimney breast. Fill one with a built-in bench and keep the other for shelves or storage. You lose the symmetry of a classic inglenook, but you gain a comfortable seat in a room that may not have space for a full recess.</p><h3>3. The fireside booth</h3><p>Two benches facing each other across a small table, set beside the fire, turn the inglenook into somewhere to eat breakfast, play cards or work on a laptop. This is the most used version in many homes. If games are part of the plan, our <a href="/blogs/home/mahjong-room-ideas/">mahjong room guide</a> covers table sizes and lighting.</p><h3>4. A stove set into a wall of storage</h3><p>In an open-plan room, build a deep wall of joinery with a stove at its centre and a long upholstered seat running along one side. The joinery can hide the flue, store logs and divide the space. Our guide to <a href="/blogs/home/timber-slat-room-divider-ideas/">timber slat room dividers</a> explores similar ways to give an open room structure without closing it in.</p><h3>5. The inglenook without a real fire</h3><p>Not every home can have a wood stove. A built-in bench beside an electric fire, a gas fire or even a well-designed radiator cover can still give you the sheltered seat that makes an inglenook appealing. The proportions and the lighting matter more than the flame.</p></section>
<section id="dimensions"><h2>Inglenook bench sizes that are actually comfortable</h2><p>Built-in seats often look generous on a drawing and feel cramped in real life. Measure a chair you like sitting in and use the figures below as a starting point, then adjust for your cushions and the people using the space.</p><div class="article-table-wrap" role="region" aria-label="Typical inglenook bench dimensions" tabindex="0"><table class="article-visual-table"><thead><tr><th>Measurement</th><th>Typical starting point</th><th>Why it matters</th></tr></thead><tbody><tr><td>Seat height with cushion</td><td>About 45 cm (18 in)</td><td>Similar to a dining chair, so feet rest flat on the floor</td></tr><tr><td>Seat depth</td><td>45 to 55 cm (18 to 22 in)</td><td>Deeper suits lounging with cushions behind you; shallower suits upright sitting</td></tr><tr><td>Length per person</td><td>At least 60 cm (24 in)</td><td>A 120 cm bench seats two adults without bumping elbows</td></tr><tr><td>Back cushion</td><td>Allow 10 to 15 cm of extra depth</td><td>Cushions eat into the seat depth you planned</td></tr><tr><td>Headroom under a beam</td><td>Check while seated and while standing up</td><td>A low beam feels cosy until you stand up into it</td></tr></tbody></table></div><p>Cushion thickness changes everything. A 10 cm seat pad on a 35 cm base gives you the same height as a 45 cm chair. Ask your joiner to build the base after you have chosen the cushions, not before.</p></section>
<section id="safety"><h2>Stoves, clearances and safety come first</h2><p>Sitting close to the fire is the point of an inglenook, so heat and safety have to be designed in from the beginning. Every stove comes with installation instructions that state the minimum distances to combustible materials such as timber benches, cushions and shelves. Those distances are not suggestions. Your bench may need to start further from the stove than the drawing suggests, or the surfaces nearest the fire may need to be stone, brick or another non-combustible material.</p><p>In England and Wales, the installation of stoves, flues and hearths is covered by <a href="https://www.gov.uk/government/publications/combustion-appliances-and-fuel-storage-systems-approved-document-j" target="_blank" rel="noopener noreferrer">Approved Document J of the Building Regulations</a>, which also requires a carbon monoxide alarm when a new or replacement fixed combustion appliance is installed. Using a registered installer, such as one listed by <a href="https://www.hetas.co.uk/" target="_blank" rel="noopener noreferrer">HETAS</a> for solid fuel, means the work can be certified. In other countries, follow local building codes and use a certified installer.</p><p>A few rules of thumb help during design:</p><ul><li>Plan the hearth before the benches. The hearth size and material are set by the stove and regulations, and the seating fits around it.</li><li>Keep cushions removable and washable, and never let fabric hang towards the stove.</li><li>Store logs where they cannot touch the stove or fall onto the hearth while it is in use.</li><li>Have the chimney swept and inspected before using an old fireplace, especially in a house you have just moved into.</li><li>Fit a carbon monoxide alarm in the room even if your area does not require it.</li></ul></section>
<section id="materials"><h2>Materials that look right and age well</h2><p>The most convincing inglenooks use a small number of honest materials. Lime plaster or limewash gives walls a soft, slightly uneven finish that catches firelight beautifully. Oak or another solid hardwood works for bench tops and beams, provided it is kept at a safe distance from the heat. Stone, slate or brick suits the hearth and the surfaces closest to the stove.</p><p>Resist the urge to add too much. A beam, a hearth, a bench and a cushion are enough. Fake beams, novelty brick slips and too many decorative objects make the space feel like a themed pub. Let wear do the work: an oak seat that darkens where people sit and a hearth with a little ash on it look more inviting than something pristine.</p><p>For fabrics, choose sturdy natural cloths such as linen, wool and cotton canvas. They are comfortable, breathable and easy to clean. Darker or patterned cushion covers hide soot and coffee better than pale ones.</p></section>
<section id="lighting"><h2>Lighting and storage for a fireside nook</h2><p>An inglenook needs its own light, because firelight alone is too dim to read by. A wall light or swing-arm lamp above each bench gives you a reading light without cluttering surfaces. Keep the bulb warm in colour so it blends with the fire, and put it on its own switch or dimmer. If you want to light a painting nearby, our guide to <a href="/blogs/home/picture-light-small-art/">picture lights for small art</a> explains sizes and placement.</p><p>Storage is where a built-in bench earns its keep. An open niche under the seat for logs is practical and looks good, as long as it is a safe distance from the stove. Drawers are easier to use than lift-up lids, especially when someone is sitting on the bench. A small shelf or ledge at shoulder height gives you somewhere to put a mug or a book.</p></section>
<section id="small"><h2>Inglenook ideas for flats and small rooms</h2><p>You do not need a farmhouse to borrow the idea. In a flat with a chimney breast, a slim stove or electric fire in the opening and a short bench in one alcove gives you a fireside seat in very little space. Where there is no chimney, a bench under a window, a deep shelf and a lamp can still create the same sense of a small, warm place to sit.</p><p>Rented homes need furniture that can leave with you. A freestanding storage bench with a thick cushion, placed in an alcove and paired with a plug-in wall light, gets surprisingly close to a built-in nook. Choose a bench with a solid back if it will sit against a wall, so it feels anchored rather than temporary.</p><p>Japanese houses have long used built-in edge spaces in a similar way. Our guide to the <a href="/blogs/home/engawa-modern-house-ideas/">engawa</a> looks at another threshold seat that sits between rooms rather than beside a fire.</p></section>
<section id="questions"><h2>Questions to ask before you build</h2><ul><li>Is the existing chimney suitable for a stove, and has it been inspected?</li><li>What clearances does the chosen stove require to combustible materials?</li><li>How big must the hearth be, and what will it be made from?</li><li>Who will certify the installation and provide the paperwork?</li><li>Can the bench be built after the cushions are chosen?</li><li>Where will logs, kindling and tools be stored?</li><li>Where do the lights, switches and sockets go?</li></ul><p>A good joiner and a qualified stove installer working together early will save you from expensive changes later. Ask both to look at the same drawing.</p></section>
<section class="article-faq"><h2>Inglenook questions</h2><h3>What is an inglenook fireplace?</h3><p>An inglenook is a recess around a fireplace with seating built into it or directly beside it. The name comes from ingle, an old word for a hearth fire, and nook, meaning a small corner.</p><h3>Can you have an inglenook with a wood burning stove?</h3><p>Yes. A stove is one of the most popular ways to use an inglenook today. The stove's installation instructions and local building rules set the safe distances to benches and other combustible materials.</p><h3>How deep should an inglenook bench be?</h3><p>A depth of about 45 to 55 cm suits most people, with a seat height of around 45 cm including the cushion. Allow extra depth for back cushions.</p><h3>Can you add an inglenook to a modern house?</h3><p>Yes. Modern inglenooks often use a stove set into a wall of joinery or a single built-in bench beside a chimney breast. Simple materials and good lighting stop it looking like a period copy.</p><h3>Do you need a chimney for an inglenook?</h3><p>Not necessarily. A built-in bench beside an electric fire, or even a sheltered bench with a lamp and shelves, can create the same cosy feeling without a flue.</p><h3>Do I need building regulations approval for a new stove?</h3><p>In England and Wales, installing a new stove or flue must meet the Building Regulations. A registered installer can certify the work. Elsewhere, check local codes before you start.</p></section>
<section class="source-note"><h2>Sources and image note</h2><p>The history of the inglenook draws on the <a href="https://en.wikipedia.org/wiki/Inglenook" target="_blank" rel="noopener noreferrer">Inglenook entry on Wikipedia</a> and <a href="https://www.homebuilding.co.uk/advice/inglenook-fireplace" target="_blank" rel="noopener noreferrer">Homebuilding &amp; Renovating</a>. Regulation details refer to England and Wales and were checked against the UK government's Approved Document J page linked above. Bench dimensions are typical starting points rather than rules. Images are natural-light still lifes created for by.foro with an image generator; they illustrate the ideas in this guide and show no real home or product.</p></section>
{end_note()}
"""

# ---------------------------------------------------------------- leather gloves

GLOVE_PRODUCTS = shop([
    ("The investment classic", "Fratelli Orsini Isabella Cashmere-Lined Lambskin Gloves",
     "Soft Italian lambskin with a full knitted cashmere lining, in a clean wrist length that sits neatly under "
     "almost any coat sleeve. The cut is simple enough to wear every day for years, and the brand sizes in half "
     "sizes, which makes a close fit easier.",
     "a camel, black or navy wool coat, daily commuting", "fratelli-orsini-isabella"),
    ("Best value", "Harssidanzar Lambskin Leather Gloves, Cashmere Lined (GL006)",
     "A long-standing Amazon favourite: lambskin outer, cashmere lining and around ten colours. It is a smart "
     "way to try a colour you are unsure about, such as burgundy or tan, before spending more.",
     "a second pair in a fashion colour, gifting", "harssidanzar-gl006"),
    ("For phones and commutes", "Isotoner Smartouch Stretch Leather Fleece-Lined Gloves",
     "Leather blended with a little stretch for a snug fit, a warm fleece lining and touchscreen-friendly "
     "fingertips, so you can answer a message at the bus stop without taking them off.",
     "busy mornings, puffers and casual coats", "isotoner-smartouch-stretch"),
    ("A longer line", "Fratelli Orsini Leonora 6-Button Cashmere-Lined Gloves",
     "A six-button glove reaches roughly six inches past the wrist, enough to meet a three-quarter or "
     "bracelet-length sleeve and keep the gap covered. Lambskin outside, cashmere inside, and a very polished "
     "look with a cropped coat.",
     "three-quarter sleeve coats, cropped jackets, elegant daywear", "fratelli-orsini-leonora"),
    ("Evening length", "WARMEN Opera Long Nappa Leather Gloves",
     "Elbow-length lambskin nappa for evening dresses, capes and sleeveless coats. The listing describes the "
     "gloves as unlined, which keeps them slim enough to slide under a sleeve, but makes them better for "
     "occasions than for long winter walks.",
     "parties, weddings, capes and short-sleeved knits", "warmen-opera-long"),
    ("Care", "Bickmore Bick 4 Leather Conditioner, 8 oz",
     "A wax-free conditioner for smooth finished leather that the maker says will not darken it. A little on a "
     "soft cloth two or three times a season keeps gloves supple. Test on a hidden spot first, and do not use it "
     "on suede or nubuck.",
     "keeping smooth leather gloves soft for years", "bick-4-conditioner"),
])

GLOVE_BODY = f"""
<p class="article-opening">To wear leather gloves well, match their length to your coat sleeve, choose a colour that either tones with your coat or contrasts with it on purpose, and make sure they fit snugly with no loose fabric at the fingertips. Wrist-length gloves suit long-sleeved coats. Longer gloves suit cropped or three-quarter sleeves. Black, chocolate brown and tan are the easiest colours to wear, and burgundy is the easiest way to add colour.</p>
<p>Gloves sit exactly where a sleeve ends, which is why they have so much influence on how finished a winter outfit looks. A good pair turns a plain coat into something deliberate. The wrong pair, too baggy or the wrong length, can make an expensive coat look borrowed.</p>
{DISCLOSURE}
<div class="summary-box" id="answer"><p class="kicker">The short answer</p><h2>Let the sleeve decide the length</h2><p>Choose wrist-length leather gloves for full-length sleeves and longer gloves for shorter sleeves, so no skin shows at the wrist. Start with black or chocolate brown, then add tan or burgundy. Buy by hand measurement, choose the lining for your climate and dry wet gloves slowly, away from radiators.</p></div>
<section id="length"><h2>Match the glove length to your coat sleeve</h2><p>The most useful rule for wearing gloves is also the simplest: the glove and the sleeve should meet or overlap. When there is a band of bare wrist between them, the outfit looks unfinished and you feel the cold exactly where your pulse is closest to the surface.</p><p>Glove lengths are traditionally measured in buttons. One button equals roughly one inch, measured from the base of the thumb. A wrist-length glove is about two buttons. A six-button glove reaches a few inches up the forearm. An opera glove, sixteen buttons or more, reaches above the elbow.</p><div class="article-table-wrap" role="region" aria-label="Glove length and coat sleeve guide" tabindex="0"><table class="article-visual-table"><thead><tr><th>Glove length</th><th>Where it ends</th><th>Wear it with</th></tr></thead><tbody><tr><td>Wrist length (about 2 button)</td><td>Just past the wrist bone</td><td>Full-length coat sleeves, tailored jackets, everyday wear</td></tr><tr><td>Gauntlet or coat length</td><td>A little higher, with a wider cuff</td><td>Bulky coats and puffers, where the cuff can sit over the sleeve</td></tr><tr><td>Six button</td><td>Mid forearm</td><td>Three-quarter or bracelet sleeves, cropped jackets</td></tr><tr><td>Opera (16 button and over)</td><td>Above the elbow</td><td>Short sleeves, capes, sleeveless coats, evening dresses</td></tr></tbody></table></div><p>With a long coat, tuck a wrist glove under the sleeve for a clean line. With a wide cuffed sleeve, let a slightly longer glove sit inside it. Gauntlet styles with a flared cuff are the exception: the cuff is designed to sit over a bulky sleeve and keep wind out.</p></section>
<section id="colour"><h2>Which colour leather gloves should you buy?</h2><p>If you only own one pair, choose the colour that works with most of your coats and shoes. Black is the obvious choice for black, grey and navy coats. Chocolate brown is softer and suits camel, cream, olive and grey. Tan or cognac is lighter and more casual, and it looks especially good against navy and charcoal.</p><p>Gloves do not need to match your shoes or bag exactly. It is enough for them to belong to the same family. Brown gloves with black boots can look intentional if something else in the outfit, a scarf or a bag, picks up the brown.</p><div class="article-table-wrap" role="region" aria-label="Leather glove and coat colour pairings" tabindex="0"><table class="article-visual-table"><thead><tr><th>Coat</th><th>Easy glove colour</th><th>A more interesting choice</th></tr></thead><tbody><tr><td>Camel</td><td>Chocolate brown</td><td>Burgundy or forest green</td></tr><tr><td>Black</td><td>Black</td><td>Burgundy, cognac or grey</td></tr><tr><td>Navy</td><td>Tan or cognac</td><td>Bright red or chocolate</td></tr><tr><td>Grey or charcoal</td><td>Black</td><td>Plum, cognac or cream</td></tr><tr><td>Cream or white</td><td>Chocolate brown</td><td>Black, for sharp contrast</td></tr><tr><td>Puffer or parka</td><td>Black or dark brown</td><td>A colour pulled from a scarf or hat</td></tr></tbody></table></div><p>Colour gloves are one of the easiest places to experiment, because they are small and easy to take off. A burgundy or green pair can make a plain coat feel new. Our guide to <a href="/blogs/fashion/how-to-wear-turquoise-accessories/">wearing turquoise accessories</a> uses the same principle: one strong note against a quiet base.</p></section>
<section id="outfits"><h2>Six ways to wear leather gloves this winter</h2><h3>Camel coat and chocolate gloves</h3><p>The classic. Add a grey or cream scarf and dark boots. The brown gloves soften the outfit in a way black never quite does, and they look even better as they age and crease.</p><h3>Black coat and burgundy gloves</h3><p>A deep red glove against a black coat is quietly glamorous. Keep everything else simple so the gloves can do the work, and repeat the colour once if you like, in a lipstick or a bag.</p><h3>Navy coat and cognac gloves</h3><p>Warm tan against cool navy is one of the most flattering pairings for daylight. It feels a little relaxed and very polished at the same time.</p><h3>Cropped jacket and six-button gloves</h3><p>A short boxy jacket or a coat with three-quarter sleeves needs a longer glove. Six-button gloves fill the gap and make the outfit look styled rather than cold.</p><h3>Puffer and touchscreen gloves</h3><p>Sleek leather gloves make a sporty puffer look more grown up. Choose a stretch or touchscreen pair if you are constantly checking your phone on the way to work.</p><h3>Evening coat and opera gloves</h3><p>Long gloves suit a cape, a short-sleeved dress or a sleeveless coat for parties. Wear rings over gloves only if they slide on easily, and keep bracelets on the outside of the leather.</p><p>Gloves also pair well with other winter details. A brooch on the coat lapel picks up the polish of leather. Our guides to <a href="/blogs/fashion/how-to-wear-brooches/">wearing brooches</a> and the <a href="/blogs/fashion/textured-brooch-trend/">textured brooch trend</a> show how. On bright winter days, add <a href="/blogs/fashion/subtle-cat-eye-sunglasses/">subtle cat-eye sunglasses</a> and the look is complete.</p></section>
<section id="fit"><h2>How should leather gloves fit?</h2><p>Leather gloves should feel snug, like a second skin, without pulling across the palm when you make a fist. The tips of your fingers should reach the ends of the glove fingers with no empty space. Leather softens and gives a little with wear, so a pair that feels slightly close on day one usually becomes perfect.</p><p>To find your size, wrap a soft tape measure around the widest part of your dominant hand, across the knuckles, leaving out the thumb. Many glove makers use this measurement in inches as the size: a 7 inch hand wears a size 7. Others convert it to small, medium and large. Check each brand's own chart, because sizing varies, and read reviews for notes about fingers running long or short.</p><p>A few signs a pair is wrong:</p><ul><li>Loose fabric at the fingertips means the gloves are too big or the fingers are too long.</li><li>Pulling between the thumb and forefinger means the gloves are too small.</li><li>A tight wrist that leaves marks will be uncomfortable all day.</li><li>A cuff that gapes lets cold air in, so choose a closer cut or a longer glove.</li></ul></section>
<section id="lining"><h2>Linings: cashmere, wool, silk, fleece or none</h2><p>The lining decides how warm your gloves are and how slim they look. Choose it for your climate and the way you actually spend time outside, whether that is a short commute or long walks.</p><div class="article-table-wrap" role="region" aria-label="Leather glove linings compared" tabindex="0"><table class="article-visual-table"><thead><tr><th>Lining</th><th>Warmth</th><th>Feel and look</th><th>Best for</th></tr></thead><tbody><tr><td>Unlined</td><td>Low</td><td>Slimmest fit, most dexterity</td><td>Driving, evening, mild days</td></tr><tr><td>Silk</td><td>Low to medium</td><td>Slim and smooth, slides on easily</td><td>Elegant daywear, autumn</td></tr><tr><td>Cashmere or cashmere blend</td><td>Medium to high</td><td>Soft and light for its warmth</td><td>Everyday winter wear</td></tr><tr><td>Wool</td><td>Medium to high</td><td>A little bulkier, hard wearing</td><td>Colder climates, long walks</td></tr><tr><td>Fleece or synthetic</td><td>Medium to high</td><td>Warm, easy care, less luxurious</td><td>Commutes, casual coats</td></tr></tbody></table></div><p>Most fashion leather gloves are not fully waterproof. They handle a damp morning, but not a snowball fight. For snow or freezing temperatures, an insulated ski glove or a mitten is the better tool.</p></section>
<section id="shop"><h2>Six leather glove picks worth buying</h2><p>These cover the main needs: an investment pair, a value pair, a practical commuter pair, two longer styles and the one product that keeps any of them looking good. We chose them for materials, lining and how easily they fit into a real winter wardrobe.</p>{GLOVE_PRODUCTS}<p>Before ordering, measure your hand and check the size chart on each listing, because sizing varies between brands. Look at the return policy too, since gloves are much easier to judge once they are on your hands.</p></section>
<section id="care"><h2>How to care for leather gloves</h2><p>Leather gloves can last for many winters with very little effort. When they get wet, blot them with a towel, reshape them while damp and let them dry flat at room temperature. Never dry them on a radiator or with a hair dryer, because fast heat makes leather stiff and can cause cracking.</p><p>Condition smooth leather two or three times a season with a wax-free conditioner, applied sparingly with a soft cloth. Suede and nubuck need a brush and a protective spray instead. Store gloves flat in a drawer, not balled up in a pocket, and keep them away from direct sunlight, which fades colour.</p><p>If a lining comes loose or a seam opens, a cobbler or tailor can often repair it cheaply. That is one of the best reasons to buy good leather in the first place.</p></section>
<section class="article-faq"><h2>Leather glove questions</h2><h3>Should leather gloves match your shoes?</h3><p>They do not need to match exactly. It is enough for gloves, shoes and bag to belong to the same colour family, or for the gloves to repeat a colour from your scarf or coat.</p><h3>What is the most versatile colour for leather gloves?</h3><p>Black and chocolate brown are the most versatile. Black suits black, grey and navy coats. Brown suits camel, cream, olive and grey.</p><h3>How tight should leather gloves be?</h3><p>Snug, with your fingertips reaching the ends and no pulling when you make a fist. Leather softens with wear, so a slightly close fit usually relaxes.</p><h3>Are leather gloves warm enough for winter?</h3><p>Lined leather gloves, especially with cashmere or wool, are warm enough for most city winters. For snow or very cold weather, choose insulated gloves or mittens.</p><h3>Can you wear long gloves in the daytime?</h3><p>Yes. Six-button gloves with a cropped or three-quarter sleeve coat look elegant in the day. Full opera gloves are usually kept for evening.</p><h3>How do you size leather gloves?</h3><p>Measure around your dominant hand at the knuckles, without the thumb. Many brands use that number in inches as the size. Always check the brand's own chart.</p></section>
<section class="source-note"><h2>Sources and image note</h2><p>Sizing and lining advice reflects common glove-making practice and published retailer guidance, including <a href="https://fratelli-orsini.com/blogs/journal/choosing-the-right-leather-gloves-a-comprehensive-guide" target="_blank" rel="noopener noreferrer">Fratelli Orsini's guide to choosing leather gloves</a>. Product details come from the Amazon listings linked above, checked on 12 December 2026. Availability and prices change, so check the listing before buying. {IMAGE_NOTE} As an Amazon Associate I earn from qualifying purchases.</p></section>
{end_note()}
"""

STORIES = [
    {
        "slug": "fir-balsam-perfume-guide", "department": "beauty", "topic": "fragrance",
        "title": "Fir Balsam Perfume Should Smell Like the Tree, Not the Air Freshener",
        "seo": "Fir Balsam Perfume: What It Smells Like and What to Buy",
        "description": "What fir balsam perfume smells like, how it differs from pine, how to wear a Christmas tree scent without smelling like a candle, and six bottles to try.",
        "deck": "Green needles, sticky resin and a little sweetness. The trick is keeping the forest and losing the novelty.",
        "alt": "Small unlabelled glass perfume bottle on a chipped white windowsill beside a cut fir branch, with a snowy garden outside",
        "images": [("fir-hero", None, None),
                   ("fir-notes", "fir-notes", "Chunks of amber conifer resin on a saucer beside a fir sprig, a dropper bottle and two blank perfume testing strips on a worn table"),
                   ("fir-dresser", "fir-dresser", "Unlabelled perfume bottle on an old chest of drawers with a cream cable-knit jumper, tan leather gloves and a fir sprig in a glass")],
        "keywords": ["fir balsam perfume", "christmas tree perfume", "perfume that smells like a christmas tree", "fir perfume", "balsam fir fragrance notes"],
        "body": FIR_BODY,
    },
    {
        "slug": "inglenook-fireplace-ideas", "department": "home", "topic": "architecture",
        "title": "An Inglenook Turns the Fire Into a Room of Its Own",
        "seo": "Inglenook Fireplace Ideas: Modern Fireside Nooks That Work",
        "description": "Inglenook fireplace ideas for modern homes: what an inglenook is, five layouts, bench sizes, stove safety, lighting, storage and small-space versions.",
        "deck": "A bench, a fire and a lower ceiling. The oldest cosy corner in the house still has a lot to teach a new one.",
        "alt": "Limewashed inglenook recess with a black wood stove on a stone hearth, oak benches with linen cushions on both sides and logs stored under one seat",
        "images": [("inglenook-hero", None, None),
                   ("inglenook-bench", "inglenook-bench", "Worn oak inglenook bench with a linen cushion and grey wool throw, birch logs stacked beneath it beside a stone hearth and stove leg"),
                   ("inglenook-small", "inglenook-small", "Small flat with a slim wood stove set into a plastered chimney breast and a built-in storage bench with a wall lamp in the alcove beside it")],
        "keywords": ["inglenook fireplace ideas", "modern inglenook", "what is an inglenook", "inglenook bench", "inglenook with wood burner"],
        "body": INGLENOOK_BODY,
    },
    {
        "slug": "how-to-wear-leather-gloves", "department": "fashion", "topic": "accessories",
        "title": "Leather Gloves Are the Winter Detail That Finishes the Coat",
        "seo": "How to Wear Leather Gloves: Length, Colour and Fit Guide",
        "description": "How to wear leather gloves with every winter coat: the right length for your sleeves, colours that work, fit, linings, care and six pairs to buy.",
        "deck": "Gloves sit exactly where the sleeve ends, which is why they decide whether a coat looks finished.",
        "alt": "Worn chocolate-brown leather gloves resting on the sleeve of a camel wool coat draped over an oak chair beside a grey scarf",
        "images": [("gloves-hero", None, None),
                   ("gloves-length", "glove-lengths", "Black wrist-length leather gloves laid beside long burgundy opera-length gloves on a linen bedspread"),
                   ("gloves-lining", "glove-lining", "Black leather glove tucked into the pocket of a charcoal herringbone coat, its cuff folded to show a grey cashmere lining")],
        "keywords": ["how to wear leather gloves", "leather gloves women", "leather gloves with coat", "glove length guide", "best leather gloves"],
        "body": GLOVE_BODY,
    },
]

SOURCES = {
    "gloves-hero": "01a26b21-4740-7ce0-9815-702d39226910/exec-e92822e9-d613-4d05-89c0-8fc2f786ed43.png",
    "gloves-length": "01a26b22-e36b-7442-9258-d419b0711f9c/exec-087c1601-16bb-4c0f-8dae-824920582374.png",
    "gloves-lining": "01a26b22-e3ce-7c43-a3c3-c3f2ef1495c0/exec-ccb73557-2fe5-4c79-9ceb-b0cc695d5637.png",
    "fir-hero": "01a26b22-e370-7662-a3db-dfea5e3b8cb2/exec-764df130-6c2e-4f46-b02a-31481e5d372a.png",
    "fir-notes": "01a26b22-e3e0-7500-87b4-b682c803b801/exec-e301f699-874a-450f-b0c9-904e7fa42761.png",
    "fir-dresser": "01a26b24-2177-7a93-98d7-bcba444b13f3/exec-addaecf5-0dfa-4f65-aadb-bf2dbd22d051.png",
    "inglenook-hero": "01a26b24-218c-7e33-8303-1ca704ec5895/exec-79991337-8ac5-48e3-bd42-7518c3b94df8.png",
    "inglenook-bench": "01a26b24-2277-7c03-844b-4a763b280981/exec-50edafb9-60f7-4edb-b736-874520005966.png",
    "inglenook-small": "01a26b24-21a8-7630-af2b-b1809d4055cc/exec-5a2707df-fadf-4fda-971c-9772bd707dea.png",
}

FORBIDDEN = ("\u2014", "\u2013")


def save_image(source: Path, stem: str) -> None:
    destination = ROOT / stem.lstrip("/")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as raw:
        image = raw.convert("RGB")
        if image.size != (1536, 1024):
            image = image.resize((1536, 1024), Image.Resampling.LANCZOS)
        image.save(str(destination) + ".jpg", quality=85, optimize=True, progressive=True)
        for width, suffix in [(1536, ""), (960, "-960"), (640, "-640")]:
            resized = image if width == 1536 else image.resize((width, round(width * 2 / 3)), Image.Resampling.LANCZOS)
            target = Path(str(destination) + suffix + ".webp")
            quality = 82
            while True:
                resized.save(target, quality=quality, method=6)
                if target.stat().st_size <= (150000 if width == 1536 else 100000) or quality <= 40:
                    break
                quality -= 5


def faq_schema(body: str) -> str:
    faq = re.search(r'<section class="article-faq">(.*?)</section>', body, re.S)
    pairs = re.findall(r"<h3>(.*?)</h3><p>(.*?)</p>", faq.group(1), re.S) if faq else []
    clean = lambda value: html.unescape(re.sub(r"<[^>]+>", "", value)).strip()
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in pairs]}
    return '<script id="article-faq-schema" type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"


def main() -> None:
    catalogue_path = ROOT / "content/articles.json"
    catalogue = json.loads(catalogue_path.read_text(encoding="utf-8"))
    additions = []
    for story in STORIES:
        for field in ("title", "seo", "description", "deck", "alt", "body"):
            for bad in FORBIDDEN:
                assert bad not in story[field], f'{story["slug"]} {field} contains a dash character {bad!r}'
        slug, department, topic = story["slug"], story["department"], story["topic"]
        url = f"/blogs/{department}/{slug}/"
        folder = f"/assets/images/blogs/{department}/{slug}"
        hero = f"{folder}/{slug}-hero"
        story["inline_sources"] = []
        for key, name, alt in story["images"]:
            stem = hero if name is None else f"{folder}/{name}"
            save_image(GEN / SOURCES[key], stem)
            if name:
                story["inline_sources"].append((key, name, alt))
        body = make_body(story)
        words = len(re.findall(r"\b[\w’-]+\b", re.sub(r"<[^>]*>", " ", body)))
        topic_label = topic.replace("-", " ").title()
        document = base.page(url, story["seo"], story["title"], story["description"], story["deck"],
                             department.title(), topic_label, hero, story["alt"], body, "BlogPosting", words,
                             story["keywords"])
        document = document.replace("</head>", faq_schema(story["body"]) + "</head>", 1)
        dest = ROOT / url.strip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(document, encoding="utf-8", newline="\n")
        additions.append({
            "title": story["title"], "seoTitle": story["seo"], "department": department, "topic": topic,
            "published": DATE, "readingMinutes": max(1, round(words / 195)), "readingWordsPerMinute": 195,
            "url": url, "excerpt": story["deck"], "metaDescription": story["description"],
            "image": {"webp": f"{hero}.webp", "fallback": f"{hero}.jpg", "alt": story["alt"], "width": 1536, "height": 1024},
            "articleSection": topic_label, "breadcrumbTopic": True,
        })
        print(url, words, "words")
    urls = {item["url"] for item in additions}
    catalogue_path.write_text(json.dumps(additions + [x for x in catalogue if x["url"] not in urls],
                                         ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
