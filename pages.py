"""Content for the service and city pages. build.py renders each one to <slug>/index.html.

Keep every page specific to its service or town. Google treats near-copies of the
same page with the city name swapped as doorway pages, so each one says something
the others don't.
"""

SITE = "https://visualeffxidahofalls.com"

REVIEWS = [
    ("I don't think I've ever had a better experience with a small business in Idaho Falls. Joe is excellent at explaining all of your options for your vehicle.", "Levi Grant"),
    ("I called multiple businesses for tint service, and this was hands down the best price. Quick communication and answered every question I had.", "Jordy Trejo"),
    ("They got my new car in quickly and returned it ASAP, even coming back in on a holiday to return it to me. Tint looks fantastic and the clear protection looks even better.", "Ethan Martin"),
    ("I can't believe what a difference ceramic tint makes with the heat inside the truck.", "Ross Davison"),
]

SERVICES = [
    ("window-tint", "Window tint"),
    ("clear-bra-ppf", "Clear bra & PPF"),
    ("home-business-window-film", "Home & business film"),
]

CITIES = [
    ("ammon", "Ammon"),
    ("rigby", "Rigby"),
    ("rexburg", "Rexburg"),
    ("shelley", "Shelley"),
    ("blackfoot", "Blackfoot"),
]

PAGES = [
    # ------------------------------------------------------------------ services
    {
        "slug": "window-tint",
        "kind": "service",
        "service_name": "Ceramic automotive window tint",
        "title": "Ceramic Window Tint in Idaho Falls, ID | Visual Effx",
        "description": "Ceramic car, truck and SUV window tint at 320 1st St, Idaho Falls. Idaho-legal shades, up to 99% UV block, price and warranty up front. Call (208) 569-3775.",
        "eyebrow": "Window tint",
        "h1": "Ceramic window tint in Idaho Falls",
        "lede": "Cooler cabs in July, less snow glare in January, and glass that stays legal on Idaho roads.",
        "image": "silverado-ev",
        "image_alt": "Chevy Silverado EV with fresh ceramic window tint at Visual Effx in Idaho Falls",
        "sections": [
            ("What you get", """
<p>Every tint job at Visual Effx starts with Joe walking around the vehicle with you. He shows you film samples in the daylight, tells you which shades are legal on which windows, and gives you a price before anything gets cut.</p>
<ul class="pg-list">
  <li><strong>Computer-cut film</strong> sized to your exact year, make and model, so the edges line up with the glass instead of leaving light gaps.</li>
  <li><strong>Ceramic film</strong> that rejects heat without having to go dark. It won't fade purple and it doesn't interfere with phones, GPS or toll tags.</li>
  <li><strong>Up to 99% UV block</strong> on every film we install, which protects your skin on long drives and keeps the dash and seats from fading.</li>
  <li><strong>The warranty explained</strong> in plain words before you agree to anything.</li>
</ul>"""),
            ("Ceramic or dyed?", """
<p>Dyed film is the cheaper option. It darkens the glass, but most of the heat still comes through, and over a few summers it can turn purple and bubble. Ceramic film uses non-metal particles that block infrared heat, so a lighter, legal shade can keep a truck cooler than a dark dyed one.</p>
<p>For drivers out here that matters twice. Summer afternoons on I-15 and US-20 bake a cab fast, and winter sun off fresh snow is some of the worst glare you'll drive in. Ceramic cuts both without making the windows hard to see out of at night.</p>"""),
            ("How dark can you go in Idaho?", """
<p>Idaho Code 49-944 sets the limits. Front side windows and the back glass need to let at least 35% of light through. Back doors can go to 20%. There's a 3% tolerance on each, windshield film has to stay above the AS-1 line, and no window can be more than 35% reflective. A doctor's note can allow darker under the medical exemption.</p>
<p>Want to see what those numbers look like from the driver's seat? Try the <a href="/#shades">shade slider on the home page</a>.</p>"""),
        ],
        "faqs": [
            ("How long does window tint take?", "It depends on the vehicle. A coupe goes faster than a crew cab with a sliding back window. Call (208) 569-3775 with the year, make and model and Joe will tell you how long to plan for."),
            ("Can I roll my windows down right after tint?", "Give the film a few days to cure before rolling the windows down. Joe will tell you the exact timing for the film you pick, since cold weather can stretch it out."),
            ("Will tint that was legal in another state pass in Idaho?", "Not always. Every state sets its own limits. If your car came from out of state with dark front windows, we can check the shade and swap the film for something legal here."),
            ("Do you tint trucks, SUVs and work equipment?", "Yes. Cars, pickups, SUVs, vans and even a Cat excavator have been through the bay."),
        ],
    },
    {
        "slug": "clear-bra-ppf",
        "kind": "service",
        "service_name": "Clear bra and paint protection film (PPF)",
        "title": "Clear Bra & Paint Protection Film (PPF) in Idaho Falls | Visual Effx",
        "description": "Clear bra paint protection film in Idaho Falls, ID. Partial front, full front and custom kits that stop rock chips from gravel and chip seal. Call (208) 569-3775.",
        "eyebrow": "Clear bra & PPF",
        "h1": "Clear bra and paint protection film in Idaho Falls",
        "lede": "Gravel trucks, chip seal and county roads are hard on paint. A clear bra takes the hit instead.",
        "image": "white-vette",
        "image_alt": "White Corvette Stingray with clear bra paint protection film at Visual Effx",
        "sections": [
            ("Why people in eastern Idaho get it", """
<p>Every summer the road crews lay fresh chip seal, and every winter the plows spread gravel and the trucks throw it back at you. It only takes a few trips up I-15 or US-20 behind a gravel hauler before the hood and bumper are peppered with chips. Touch-up paint never quite matches, and a full respray costs far more than film.</p>
<p>Paint protection film is a clear urethane layer that goes over the factory paint. Rocks hit the film instead of the clear coat. Light swirls and scuffs in the film fade out with heat from the sun, which is what installers mean by self-healing.</p>"""),
            ("Coverage options", """
<ul class="pg-list">
  <li><strong>Partial front.</strong> The front of the hood and fenders, the bumper and the mirrors. The budget option that covers where most chips land.</li>
  <li><strong>Full front.</strong> The whole hood, full fenders, bumper, mirrors and headlights. No film line across the middle of the hood.</li>
  <li><strong>High-impact extras.</strong> Rocker panels, door edges, door cups, behind the rear wheels on trucks, and the top of the rear bumper where things get loaded.</li>
  <li><strong>Headlights only.</strong> Keeps lenses from pitting and yellowing. Pairs well with <a href="/#services">headlight restoration</a> on older vehicles.</li>
</ul>
<p>Joe will look at how you drive and where the vehicle gets parked, then recommend the coverage that makes sense instead of upselling the biggest kit.</p>"""),
            ("Clear bra and tint together", """
<p>A lot of customers do both in one visit, especially on a new vehicle. Ethan Martin put it simply in his review: "Tint looks fantastic and the clear protection looks even better." Ask for both on the quote and you'll get one price.</p>"""),
        ],
        "faqs": [
            ("Can you see a clear bra on the car?", "From normal viewing distance, barely. On close inspection you may see the edge of the film. Full-panel coverage hides the edges by wrapping them around the panel."),
            ("How is a clear bra different from ceramic coating?", "Ceramic coating is a thin liquid layer that makes paint glossy and easy to wash, but it won't stop a rock. Paint protection film is a physical layer thick enough to take the chip. Some people put coating on top of film."),
            ("Is a clear bra worth it on a used vehicle?", "Often, yes, especially if the paint is still in good shape. Film can't hide chips that are already there, so it's best on paint you want to keep looking the way it does now."),
            ("Do you do PPF on trucks?", "Yes. Hoods, bumpers, fender flares and the area behind the wheels on pickups all take film well."),
        ],
    },
    {
        "slug": "home-business-window-film",
        "kind": "service",
        "service_name": "Residential and commercial window film",
        "title": "Home & Business Window Tinting in Idaho Falls | Visual Effx",
        "description": "Residential and commercial window film in Idaho Falls: solar, privacy, decorative and security film that cuts heat, glare and fading. Call (208) 569-3775.",
        "eyebrow": "Home & business film",
        "h1": "Home and business window tinting in Idaho Falls",
        "lede": "Cut the heat, glare and fading coming through your windows without losing the view.",
        "image": "hero-wide",
        "image_alt": "The Visual Effx shop on 1st Street in Idaho Falls",
        "sections": [
            ("What window film fixes", """
<ul class="pg-list">
  <li><strong>West-facing rooms that cook in the afternoon.</strong> Solar film rejects a big share of the sun's heat so the AC isn't fighting the glass all summer.</li>
  <li><strong>Glare on screens and TVs.</strong> Offices and living rooms get usable again in the late-day sun.</li>
  <li><strong>Faded floors and furniture.</strong> Film blocks up to 99% of UV, the main cause of fading.</li>
  <li><strong>Privacy.</strong> Frosted and one-way options for bathrooms, street-facing rooms and conference rooms.</li>
  <li><strong>Storefront looks.</strong> Decorative film and frosted patterns for offices and shops.</li>
  <li><strong>Security.</strong> Thicker safety film that holds broken glass together.</li>
</ul>"""),
            ("How it works", """
<p>Call or send the form with a rough count of windows and what's bothering you about them. Joe will set a time to look at the glass, bring samples, and give you a price. Architectural film carries the manufacturer's limited lifetime warranty, and he'll explain what that covers before the job starts.</p>
<p>Film is a fraction of the cost of replacing windows, and you can change it later if you move or redecorate.</p>"""),
        ],
        "faqs": [
            ("Will window film make my house dark?", "Not unless you want it to. Many solar films are close to clear and still cut a lot of heat. You'll see samples on your own glass before deciding."),
            ("Can you put film on double-pane windows?", "Usually, yes, but the film has to be the right type for the glass so it doesn't cause stress cracks. That's part of what Joe checks when he looks at the windows."),
            ("Do you do offices and storefronts?", "Yes. Solar, privacy, decorative and security film for businesses around Idaho Falls."),
        ],
    },

    # -------------------------------------------------------------------- cities
    {
        "slug": "ammon",
        "kind": "city",
        "city": "Ammon",
        "title": "Window Tint & Clear Bra for Ammon, ID | Visual Effx",
        "description": "Ammon and Iona drivers: ceramic window tint, clear bra and home window film about 10 minutes away at 320 1st St, Idaho Falls. 5.0 on Google. (208) 569-3775.",
        "eyebrow": "Ammon & Iona",
        "h1": "Window tint and clear bra for Ammon",
        "lede": "About ten minutes from most of Ammon, and a little more from Iona.",
        "image": "blue-truck",
        "image_alt": "Window film going on a blue truck in the Visual Effx bay",
        "sections": [
            ("Close enough to wait or drop off", """
<p>Visual Effx is at 320 1st St, just east of downtown Idaho Falls. From most Ammon neighborhoods that's around a ten-minute drive, and Iona is closer to fifteen. If you can't wait around, ask about dropping the car off in the morning and picking it up after work.</p>
<p>Call ahead at <a href="tel:+12085693775">(208) 569-3775</a> and Joe will give you a time slot so you're not waiting around.</p>"""),
            ("Family SUVs and newer builds", """
<p>Ammon has grown fast, and its driveways are full of family SUVs and minivans. Ceramic tint on the back doors keeps the summer sun off kids in car seats, and every film we install blocks up to 99% of UV. Front doors stay at Idaho's 35% limit.</p>
<p>Newer houses in Ammon and Iona often have big west-facing windows that heat up the living room every afternoon. <a href="/home-business-window-film/">Home window film</a> cuts that heat and the glare on the TV without making the room feel dark.</p>"""),
            ("Commuting into town every day", """
<p>Daily trips down 17th Street and Sunnyside add up to a lot of sun through the windshield and a lot of road grit on the hood. A <a href="/clear-bra-ppf/">clear bra</a> on the front end stops the chips before they start, and <a href="/window-tint/">ceramic tint</a> keeps the cab cooler while you sit at the lights.</p>"""),
        ],
        "faqs": [
            ("Do you come to Ammon?", "Vehicle work is done at the shop on 1st St in Idaho Falls, where the bay is clean and the lighting is right for film. For home and business window film, Joe comes to you."),
            ("How dark can I tint in Ammon?", "Ammon follows Idaho state law: 35% on the front doors and back glass, 20% on the back doors, with 3% tolerance."),
        ],
    },
    {
        "slug": "rigby",
        "kind": "city",
        "city": "Rigby",
        "title": "Window Tint & Clear Bra for Rigby, ID | Visual Effx",
        "description": "Rigby and Ucon: ceramic window tint, clear bra for trucks and farm rigs, about 20 minutes down US-20 at 320 1st St, Idaho Falls. (208) 569-3775.",
        "eyebrow": "Rigby & Ucon",
        "h1": "Window tint and clear bra for Rigby",
        "lede": "About 20 minutes down US-20. Ucon is right on the way.",
        "image": "red-truck-boards",
        "image_alt": "Red pickup with running boards and tint from Visual Effx",
        "sections": [
            ("The drive from Jefferson County", """
<p>From Rigby, take US-20 south toward Idaho Falls. Visual Effx sits at 320 1st St, just east of downtown, about 20 minutes door to door. From Ucon it's closer to 15. Call first at <a href="tel:+12085693775">(208) 569-3775</a> and Joe will line up a time so the trip is worth it.</p>"""),
            ("Built for trucks and gravel roads", """
<p>A lot of Rigby driving happens on county roads and gravel lanes, and pickups and farm rigs take the brunt of it. Rocks off the tires chip the rocker panels and the area behind the wheels, and anything you follow on US-20 throws grit at the hood.</p>
<p>A <a href="/clear-bra-ppf/">clear bra</a> on the front end, plus film behind the wheels and on the rockers, keeps the paint from getting sandblasted.</p>
<p>Inside, <a href="/window-tint/">ceramic tint</a> keeps a cab cooler in hay season without going darker than Idaho allows. And if the truck needs running boards, tail lights or a bed cover, we install those too.</p>"""),
            ("Old headlights?", """
<p>Work trucks that live outside end up with yellow, foggy headlights. Restoration is usually done in a single visit and costs a fraction of new housings. Add a strip of PPF over the lenses afterward and they stay clear a lot longer.</p>"""),
        ],
        "faqs": [
            ("Is it worth driving from Rigby for tint?", "Customers make the trip for the 5.0 Google rating and for getting a straight price and warranty explanation up front. Call and get a quote first, then decide."),
            ("Can you tint farm equipment?", "Yes. Cabs on tractors, loaders and excavators can be tinted. We've had a Cat excavator in the bay."),
        ],
    },
    {
        "slug": "rexburg",
        "kind": "city",
        "city": "Rexburg",
        "title": "Window Tint & Clear Bra for Rexburg, ID | Visual Effx",
        "description": "Rexburg drivers and BYU-Idaho students: Idaho-legal ceramic tint and clear bra about 30 minutes down US-20 in Idaho Falls. 5.0 on Google. (208) 569-3775.",
        "eyebrow": "Rexburg & Madison County",
        "h1": "Window tint and clear bra for Rexburg",
        "lede": "About half an hour down US-20. Get a price by phone before you make the drive.",
        "image": "vette-stripes",
        "image_alt": "Corvette with racing stripes installed by Visual Effx",
        "sections": [
            ("Worth the half hour", """
<p>Visual Effx is at 320 1st St in Idaho Falls, about 30 minutes south of Rexburg on US-20. Because it's a drive, the easiest way to start is a call or text to <a href="tel:+12085693775">(208) 569-3775</a> with your year, make and model. You'll get a real price and a time slot before you leave town.</p>
<p>If you're already headed to Idaho Falls for shopping or appointments, that's a good day to drop the car off.</p>"""),
            ("Students: is your tint legal here?", """
<p>A lot of cars around BYU-Idaho came from other states, and tint that passed back home doesn't always pass in Idaho. Here the front side windows and the back glass need to let in at least 35% of light, and the back doors at least 20%, with a 3% tolerance.</p>
<p>If you're not sure what's on your car, call and ask. We can check it and swap the front windows to a legal ceramic film if needed. The <a href="/#shades">shade slider on the home page</a> shows what each percentage looks like.</p>"""),
            ("Long winters, bright snow", """
<p>Rexburg gets serious winters, and sun on fresh snow is blinding. <a href="/window-tint/">Ceramic tint</a> cuts glare and heat without going darker than the law allows, so you can still see well at night. For the front end, a <a href="/clear-bra-ppf/">clear bra</a> takes the gravel the plows leave on US-20 so your paint doesn't.</p>"""),
        ],
        "faqs": [
            ("Do you have a shop in Rexburg?", "No. The only shop is at 320 1st St in Idaho Falls. Rexburg customers drive down or drop off the vehicle for the day."),
            ("Can I get a quote without driving down?", "Yes. Call or text (208) 569-3775, or use the form on this page with your year, make and model."),
        ],
    },
    {
        "slug": "shelley",
        "kind": "city",
        "city": "Shelley",
        "title": "Window Tint & Clear Bra for Shelley, ID | Visual Effx",
        "description": "Shelley and Firth: ceramic window tint, clear bra, headlight restoration and truck accessories about 15 minutes north at 320 1st St, Idaho Falls. (208) 569-3775.",
        "eyebrow": "Shelley & Firth",
        "h1": "Window tint and clear bra for Shelley",
        "lede": "About 15 minutes north on US-91 or I-15. Quick enough to drop off and get a ride back.",
        "image": "white-silverado",
        "image_alt": "White Chevy Silverado in the Visual Effx bay",
        "sections": [
            ("Getting here", """
<p>From Shelley, head north on US-91 or hop on I-15 to Idaho Falls. The shop is at 320 1st St, just east of downtown, roughly 15 minutes away. Firth adds a few minutes more. Call <a href="tel:+12085693775">(208) 569-3775</a> and Joe will set a time.</p>"""),
            ("Trucks, tint and headlights", """
<p>Shelley is truck country. For pickups that work for a living, the jobs that make the most sense are <a href="/window-tint/">ceramic tint</a> to keep the cab cool in harvest season, a <a href="/clear-bra-ppf/">clear bra</a> for the hood and bumper, and headlight restoration on lenses that have gone yellow from years outside.</p>
<p>Running boards, LED and smoked tail lights and bed covers are installed in the same bay, so you can get the truck done in one trip.</p>"""),
            ("At home, too", """
<p>Farmhouse windows facing the afternoon sun can make a room unbearable in July. <a href="/home-business-window-film/">Home window film</a> cuts that heat and stops floors and furniture from fading.</p>"""),
        ],
        "faqs": [
            ("Do you install truck accessories?", "Yes. Running boards, tail lights, bed covers and leather interiors. Joe helps you pick parts that fit the truck and the budget."),
            ("What's the tint limit in Bingham County?", "The same as the rest of Idaho: 35% on the front doors and back glass, 20% on the back doors, with 3% tolerance."),
        ],
    },
    {
        "slug": "blackfoot",
        "kind": "city",
        "city": "Blackfoot",
        "title": "Window Tint & Clear Bra for Blackfoot, ID | Visual Effx",
        "description": "Blackfoot drivers: ceramic window tint, clear bra and home window film about 25 minutes up I-15 at 320 1st St, Idaho Falls. 5.0 on Google. (208) 569-3775.",
        "eyebrow": "Blackfoot",
        "h1": "Window tint and clear bra for Blackfoot",
        "lede": "About 25 minutes up I-15. Call for a price before you make the trip.",
        "image": "toy-hauler",
        "image_alt": "Truck and toy hauler at the Visual Effx shop",
        "sections": [
            ("Up I-15 to Idaho Falls", """
<p>From Blackfoot it's a straight shot north on I-15 to Idaho Falls. Take the exit toward downtown, and the shop is at 320 1st St, just east of the center of town. Most people make it in about 25 minutes.</p>
<p>Call or text <a href="tel:+12085693775">(208) 569-3775</a> first. You'll get a price and a time, so the drive isn't a guess.</p>"""),
            ("Highway miles and rock chips", """
<p>If you commute on I-15, your front end is taking a steady stream of rocks from trucks and trailers. A <a href="/clear-bra-ppf/">clear bra</a> on the hood, bumper, mirrors and headlights keeps the factory paint clean, which matters when it comes time to sell or trade in.</p>
<p>Towing a camper or toy hauler to the reservoir? Film on the lower panels and behind the wheels helps there too.</p>"""),
            ("Cooler on the open road", """
<p>Long stretches of highway in the afternoon sun heat up a cab fast. <a href="/window-tint/">Ceramic tint</a> rejects a lot of that heat without going darker than Idaho allows, and it blocks up to 99% of UV on the side of you that faces the sun the whole drive.</p>"""),
        ],
        "faqs": [
            ("Is there a Visual Effx in Blackfoot?", "No. The one shop is at 320 1st St in Idaho Falls."),
            ("Do you give prices over the phone?", "Yes. Call or text (208) 569-3775 with the year, make and model and you'll get a price up front."),
        ],
    },
]
