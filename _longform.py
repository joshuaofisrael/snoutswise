"""Long guides and page expansions added 9 Dec 2026.

Bodies use {R} for the site-relative prefix. _build.py was not run.
The HTML files are the pages GitHub Pages will serve.
"""

# --- figures reused from files already in the repo ---

def ai(slug, alt):
    return ('<figure class="photo ai"><img src="{R}img/%s.webp" width="1280" height="720" alt="%s" loading="lazy" decoding="async">'
            '<figcaption>AI generated image, made for SnoutsWise. It is an illustration in a photo style, not a real photograph of a real event. '
            '<a href="{R}image-policy/">Image policy</a></figcaption></figure>' % (slug, alt))

def photo(slug, alt, source, author, licence, licence_url):
    if licence_url:
        lic = '<a href="%s" rel="noopener license">%s</a>' % (licence_url, licence)
    else:
        lic = licence
    return ('<figure class="photo"><img src="{R}img/%s-900.webp" srcset="{R}img/%s-450.webp 450w, {R}img/%s-900.webp 900w" '
            'sizes="(max-width: 820px) 92vw, 720px" width="900" height="600" alt="%s" loading="lazy" decoding="async">'
            '<figcaption>Photo: <a href="%s" rel="noopener">%s</a>, %s, via Wikimedia Commons (cropped). '
            '<a href="{R}image-policy/">Image policy</a> &middot; <a href="{R}credits/">All photo credits</a></figcaption></figure>'
            % (slug, slug, slug, alt, source, author, lic))

KIBBLE = photo(
    "kibble-measuring-cup",
    "A steel measuring cup filled with dry dog kibble",
    "https://commons.wikimedia.org/wiki/File:Kibbles_How_Others_See_Me.jpg",
    "carterse", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
PUPPY = photo(
    "golden-retriever-puppy",
    "A fluffy golden retriever puppy resting its chin and paws on a green wooden step",
    "https://commons.wikimedia.org/wiki/File:Callie_the_golden_retriever_puppy.jpg",
    "MichaelMcPhee", "CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")
BEAGLE = photo(
    "beagle-sleeping",
    "A tricolor beagle fast asleep on a blanket",
    "https://commons.wikimedia.org/wiki/File:Beagle_sleeping_in_Hautmont_(DSC07212).jpg",
    "Trougnouf (Benoit Brummer)", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")
DALMATIAN = photo(
    "dalmatian-fetch",
    "A Dalmatian bounding across a dry field with a stick in its mouth",
    "https://commons.wikimedia.org/wiki/File:Dalmatian_fetching_a_stick.jpg",
    "Lucasbosch", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
PLAY = photo(
    "puppies-playing",
    "Two sandy colored puppies play wrestling on dry ground, one standing over the other",
    "https://commons.wikimedia.org/wiki/File:Two_puppies_playing_together_one_standing_over_the_other_at_golden_hour_in_Don_Det_Laos.jpg",
    "Basile Morin", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
SCOTTIE = photo(
    "scottie-and-westie",
    "A black Scottish Terrier and a white West Highland White Terrier sitting side by side on a brown sofa",
    "https://commons.wikimedia.org/wiki/File:Blossom_and_Laysha.jpg",
    "Carlos Valenzuela", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
RECOVERY = photo(
    "puppy-recovery-collar",
    "A small fluffy white puppy wearing a blue inflatable recovery collar after surgery",
    "https://commons.wikimedia.org/wiki/File:Puppy_with_a_blow-up_collar_(53254).jpg",
    "Rhododendrites", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")

FOOD_BODY = r"""
<h2>Start on the back of the bag</h2>
<p>The front of a dog food bag is an advertisement. The sentence that tells you whether the food can be the whole diet sits on the back, usually in small type under the guaranteed analysis. The <a href="https://www.fda.gov/animal-veterinary/animal-health-literacy/complete-and-balanced-pet-food" rel="noopener">FDA's page on "complete and balanced" pet food</a> says that phrase means the product is intended as the sole diet. Treats, snacks, and supplements usually are not, so they often skip the claim.</p>
<p>To print "complete and balanced" in that statement, the FDA says a dog food must do one of two things. It must meet an AAFCO Dog Food Nutrient Profile, or it must pass a feeding trial that uses AAFCO procedures. Meeting a profile means every nutrient on that profile is present at the recommended level. A seal from some other club is not, in the FDA's words, an assurance of nutritional adequacy.</p>
<p><a href="https://www.aafco.org/consumers/understanding-pet-food/reading-labels/" rel="noopener">AAFCO's own guide to reading labels</a> splits the words. "Complete" means the product contains all the required nutrients. "Balanced" means those nutrients are in the right ratios. The statement has to name a life stage. The stages AAFCO recognizes are gestation and lactation, growth, maintenance, and all life stages. A growing puppy and a nursing dog need a different pattern of nutrients than a neutered adult who spends the day on the sofa. A maintenance food can be too thin for growth. An all life stages food is built to the tougher growth and reproduction standard, and the FDA says it can also be fed for maintenance, even though a healthy adult does not need the extra.</p>
<p>You will see one of three sentences. AAFCO prints them in a fixed shape so you can compare bags.</p>
<ul>
<li>"(Name) is formulated to meet the nutritional levels established by the AAFCO Dog Food Nutrient Profiles for (life stage)."</li>
<li>"Animal feeding tests using AAFCO procedures substantiate that (Name) provides complete and balanced nutrition for (life stage)."</li>
<li>A rarer third line says the food provides complete and balanced nutrition and is comparable to a product that passed feeding tests. AAFCO calls these family products. The recipe is close to a tested lead product, not identical to it.</li>
</ul>
<p>Formulated to a profile means the recipe was built to hit the numbers. A feeding trial means dogs ate the food under AAFCO's protocol. Neither sentence is a ranking of brands. A food can pass and still be a poor fit for your dog's calories, teeth, or a disease your vet is managing. If the statement says the product is for intermittent or supplemental feeding only, it is not the whole diet. Snacks can skip the statement when the front of the package says "snack" or "treat" in an obvious way.</p>
<p>The <a href="https://wsava.org/wp-content/uploads/2021/04/Selecting-a-pet-food-for-your-pet-updated-2021_WSAVA-Global-Nutrition-Toolkit.pdf" rel="noopener">WSAVA Global Nutrition Committee's 2021 pet food selection sheet</a> uses the same idea and adds a practical cap. Foods labeled for short term, intermittent, or complementary feeding should stay at 10 percent or less of the diet, unless a vet is directing a therapeutic food. WSAVA also notes that an all life stages diet is formulated for reproduction and growth. If your household has a puppy who will be a large adult, read past the slogan. <a href="https://assets.ctfassets.net/pc5e1rlgfrov/3LCwCg0DYAZWwGGuATRFEM/e73ef794ec0f870ee8980a4477129413/2024_AAFCO_Model_Regulations.pdf" rel="noopener">AAFCO's 2024 model regulations</a> treat dogs over 70 lb as adults as their own case when a company wants an unqualified all life stages claim. Ask the maker, or your vet, whether that bag is appropriate for large breed growth. Do not guess a calcium number off a blog.</p>

<h2>What the product name is actually promising</h2>
<p>Shoppers buy the name. AAFCO and the FDA both police it, because "chicken" and "with chicken" are not the same promise. The percentages below are the ones in the <a href="https://web.archive.org/web/20190912040843/https://www.fda.gov/animal-veterinary/animal-health-literacy/pet-food-labels-general" rel="noopener">FDA's pet food label explainer</a> (the animal health literacy page, as archived 12 September 2019) and they match the rules on AAFCO's current reading labels page.</p>
<div class="tablewrap"><table>
<thead><tr><th>If the name looks like</th><th>The named ingredient must be at least</th><th>What people miss</th></tr></thead>
<tbody>
<tr><td>Beef for Dogs</td><td>95 percent of the product, not counting water added for processing, and still 70 percent once that water is counted</td><td>When two ingredients share the name, they combine to 95 percent, each one is at least 3 percent, and the first name is the larger share. A coined spelling does not get you out of the rule.</td></tr>
<tr><td>Beef Dinner, Chicken Formula, Lamb Platter</td><td>25 percent, not counting processing water, and still 10 percent with that water in. Each named ingredient at least 3 percent.</td><td>Only a quarter of the product has to be the ingredient in the name. It may sit third or fourth on the ingredient list. Check the list. A "chicken formula" can still contain more fish than chicken.</td></tr>
<tr><td>Dog Food With Beef</td><td>3 percent of each ingredient after the word "with"</td><td>This is the trap. "Cat Food With Tuna" needs 3 percent tuna. "Tuna Cat Food" needs 95 percent. Same shelf, different food.</td></tr>
<tr><td>Beef Flavor Dog Food</td><td>No set percentage. Enough that the flavor can be detected.</td><td>The word flavor has to be as prominent as the ingredient word. The flavor often comes from a digest, a meal, or a broth, not from a slab of meat.</td></tr>
</tbody></table></div>
<p>AAFCO's 100 percent rule is the odd one out, and it almost only fits treats. "All beef jerky" has to be beef aside from water added for processing, a marker so people do not eat it, and trace preservatives or condiments.</p>
<p>A picture of a dog is not enough to say the food is for dogs. AAFCO requires the species on the principal display panel, in words. "New" is allowed for six months of production, then it is not new. "Proven" is not allowed unless the company has scientific or empirical evidence. A comparison such as "dogs prefer this to brand X" has to be backed up, and it expires after a year unless they test it again.</p>

<h2>The ingredient list is a weight list, not a quality list</h2>
<p>Every ingredient is listed by its official name, heaviest first, as it goes into the recipe, water included. The list does not tell you the percentage. It does not allow brand names, and it does not allow quality grades. Collective bins such as "grain products" are for livestock feed, not pet food. The type, size, style, and color of the ingredient names have to match, so a company cannot shout "CHICKEN" and whisper the rest. If the meat is not from cattle, swine, sheep, or goats, the species has to be named. Venison has to say venison.</p>
<p>That water rule is why the first ingredient fools people. The FDA walks through it with rough moisture figures. Meat is about 75 percent water. Meat meal has had fat and water cooked off, so it is about 10 percent moisture, and what remains is mostly protein and minerals. A food that lists "meat" first and corn second can still deliver less animal source protein than a food that lists corn first and meat meal second, once you imagine the water gone. The FDA is careful about the next step. Meat meal is not meat. The official definition of meat is clean muscle, with or without the fat and skin that normally come with it. Meat meal is a rendered product and can include tissues you would not call meat. Dogs do not share our disgust, and a meal can carry more minerals than fresh meat. The label still has to use the right name. A food made with lamb meal cannot be called a lamb dinner.</p>
<p>Further down the list, chemical looking names are usually vitamins and minerals. They have to be allowed for that use. The FDA's explainer also records two cases where an additive's story changed. Propylene glycol, once used to keep soft moist cat food damp, was later barred from cat food after studies showed it shortened red blood cell survival in cats. Ethoxyquin, an antioxidant, drew owner reports of harm that the agency did not find supported at the approved dose. Later company studies found a liver pigment and higher liver related enzymes. The health meaning of those findings was unknown, and the FDA asked the industry to cut the maximum in dog food from 150 ppm to 75 ppm. Most foods that used it were already under the lower number. That is a useful reminder. A scary chemical name is not automatically a scandal, and a friendly word like "natural" is not automatically a clean bill.</p>

<h2>Guaranteed analysis, and the math that makes canned food look low in protein</h2>
<p>At a minimum the guaranteed analysis states crude protein (minimum), crude fat (minimum), crude fiber (maximum), and moisture (maximum). "Crude" is the lab method, not an insult. AAFCO notes that crude protein comes from measuring nitrogen and multiplying by 6.25. That count includes nitrogen that is not protein. A bigger crude protein number is not a quality medal.</p>
<p>The guarantees are "as fed," meaning as the food sits in the bag or can. Two dry foods can be compared that way. A dry food and a canned food cannot, because canned food is mostly water. The FDA's typical figures are 75 to 78 percent moisture for canned food and 10 to 12 percent for dry. The maximum moisture is 78 percent unless the label says stew, in sauce, in gravy, or something like it. Some of those wetter products have tested at 87.5 percent moisture, which is only 12.5 percent dry matter, half of a can at 75 percent moisture.</p>
<p>Here is the FDA's own comparison, so you can see the trick. A canned food guarantees 8 percent crude protein and 75 percent moisture, so it is 25 percent dry matter. A dry food guarantees 27 percent protein and 10 percent moisture, so it is 90 percent dry matter. Dry matter protein is the guarantee divided by the dry matter, times 100.</p>
<div class="tablewrap"><table>
<thead><tr><th></th><th>Canned, as fed</th><th>Dry, as fed</th></tr></thead>
<tbody>
<tr><td>Crude protein on the label</td><td>8 percent</td><td>27 percent</td></tr>
<tr><td>Moisture</td><td>75 percent</td><td>10 percent</td></tr>
<tr><td>Dry matter</td><td>25 percent</td><td>90 percent</td></tr>
<tr><td>Protein on a dry matter basis</td><td>8 divided by 25, times 100 = 32 percent</td><td>27 divided by 90, times 100 = 30 percent</td></tr>
</tbody></table></div>
<p>The can wins, slightly, once the water is removed. The FDA's shortcut, if you do not want the division, is that dry food has about four times as much dry matter as a typical can, so multiply the canned guarantees by four before you compare them to a kibble. Use the real moisture numbers when you have them. The shortcut is for a typical can, not for a stew at 87 percent water.</p>
<p>A few extra rules are worth knowing if the bag is making a fuss. A low fat claim has to guarantee both the minimum and the maximum fat. Ash, if they list it, is a maximum and it sits right after moisture. Extra nutrients follow the order in the AAFCO profiles. Anything that is not recognized as an essential nutrient needs an asterisk and the line "Not recognized as an essential nutrient by the AAFCO Dog Food Nutrient Profiles."</p>

<h2>Calories, feeding directions, and the words that do not mean anything</h2>
<p>Two foods for the same life stage can deliver very different calories in a "cup." The FDA says the calorie statement has to be in kilocalories per kilogram and also in a household unit such as per cup or per can. WSAVA's North American label sheet adds that if the calories were measured in a feeding test, the heading says calorie content (fed). If they were estimated, it says calorie content (calculated). The estimate uses 3.5 kcal per gram of protein, 8.5 for fat, and 3.5 for ELN, which is the sheet's calculated carbohydrate figure, and it uses average values rather than the minimums in the guaranteed analysis. In the United States that calorie line is required. In a lot of other countries it is not, and WSAVA says to ask the company when the bag leaves it off.</p>
<p>Feeding directions are a starting guess. The FDA says makers often set them for the animal with the biggest appetite, and that breed, temperament, and the house you live in all move the real amount. Start at the printed amount. Then feed more or less so an adult holds a healthy weight, or so a puppy grows at a sensible rate. A nursing mother should be offered all she wants. Our <a href="{R}how-much-to-feed-a-dog.html">feeding calculator</a> uses the resting energy formula and AAHA life stage factors, and the <a href="{R}blog/is-my-dog-overweight.html">body condition score page</a> is how you tell whether the cup is too big. The bag cannot see your dog.</p>
<p>"Premium," "super premium," "gourmet," and "holistic" do not raise the nutritional bar. The FDA says a premium food does not have to use different ingredients or meet a higher standard than any other complete and balanced food. WSAVA says the same about holistic and premium. They are marketing. "Natural," in the FDA explainer, is mostly a claim that the food skips artificial flavors, colors, and preservatives. It is not a synonym for organic, and it does not tell you the food passed a feeding trial. Artificial flavors are already uncommon in pet food. The usual exception the FDA mentions is smoke or bacon flavor on some treats. High fat kibble still needs a preservative so the fat does not go rancid. Mixed tocopherols, a vitamin E source, are the "natural" option, and the FDA notes they may not work as well as the synthetic ones.</p>
<p>"Senior" is another soft word. The FDA says there is little information on the true needs of those narrower claims, and no rules written for them. A senior diet still has to meet adult maintenance. It does not have to do anything else. If your older dog is losing muscle or has kidney disease, the bag's senior badge is not a diagnosis. That is a vet conversation, and it may end in a therapeutic diet that is deliberately below a normal profile. Those foods carry the intermittent or supplemental statement for a reason.</p>

<h2>Who made it, and what to ask them</h2>
<p>The name and address on the bag are the guarantor, the party responsible for the food. "Manufactured by" means they made it. "Manufactured for" or "distributed by" means someone else made it, and the name on the label is still who you call. A street address can be omitted if the city is in a directory. A phone number is voluntary, and the FDA says to use it.</p>
<p>WSAVA's sheet is blunter about the phone call. Ask whether the company employs a nutritionist, and get the name. The qualifications they treat as appropriate are a PhD in animal nutrition, or board certification by the American College of Veterinary Nutrition or the European College of Veterinary Comparative Nutrition. A consultant who visits twice a year is not the same as a staff nutritionist. Ask who actually formulated the recipe. Veterinary school does not teach pet food formulation. Ask what quality control they run on ingredients and on the finished food, including nutrients, bacteria, and shelf life. Ask whether any nutrition study was published in a peer reviewed journal. Companies do not have to do research to sell food. WSAVA's point is that doing it, and letting you read it, is a sign of how seriously they take the work. If they will not answer, that is an answer. You can still read the adequacy statement. You just should not pretend the website's farm photograph did the job.</p>
<p>None of this picks a brand for you. It tells you which lines on the bag are regulated claims and which lines are mood. If you want the calorie math for the dog in front of you, use the <a href="{R}how-much-to-feed-a-dog.html">feeding calculator</a>. If a treat is the question, the <a href="{R}can-dogs-eat.html">food table</a> is the page, and <a href="{R}games/snack-or-nope/">Snack or Nope?</a> is the short version of the same sources.</p>
"""

FOOD_FAQ = [
    ("Does complete and balanced mean it is a good food?",
     "It means the maker claims the food meets an AAFCO nutrient profile or passed an AAFCO feeding trial for a named life stage. It is not a ranking of brands, and it does not know your dog's weight or illnesses."),
    ("Is the first ingredient the one that matters most?",
     "It is the heaviest ingredient as it was added, water included. The FDA's example shows a wet meat can outrank a dry meal on the list and still supply less animal protein once the water is removed."),
    ("Can I feed a dinner or a topper as the only food?",
     "Only if the nutritional adequacy statement says the food is complete and balanced for the right life stage. If it says intermittent or supplemental, or the front says treat, WSAVA says keep it to 10 percent or less of the diet."),
    ("What should I do if the company will not name a nutritionist?",
     "WSAVA says to ask for the name and the qualification. A refusal does not make the food illegal. It does mean you are choosing on the adequacy statement and the calorie line, not on a story."),
    ("Why does canned food look lower in protein than kibble?",
     "The guarantee includes the water. Convert both to a dry matter basis before you compare them. In the FDA's sample, 8 percent protein in a can at 75 percent moisture is 32 percent protein on a dry matter basis."),
]

FOOD_SOURCES = [
    ("Complete and Balanced Pet Food", "U.S. Food and Drug Administration", "https://www.fda.gov/animal-veterinary/animal-health-literacy/complete-and-balanced-pet-food"),
    ("Pet Food Labels, General (archived 12 September 2019)", "U.S. Food and Drug Administration", "https://web.archive.org/web/20190912040843/https://www.fda.gov/animal-veterinary/animal-health-literacy/pet-food-labels-general"),
    ("Reading Labels", "Association of American Feed Control Officials", "https://www.aafco.org/consumers/understanding-pet-food/reading-labels/"),
    ("Model Regulations for Pet Food and Specialty Pet Food (2024), including the large size dog rule (over 70 lb as an adult) for all life stages claims", "Association of American Feed Control Officials", "https://assets.ctfassets.net/pc5e1rlgfrov/3LCwCg0DYAZWwGGuATRFEM/e73ef794ec0f870ee8980a4477129413/2024_AAFCO_Model_Regulations.pdf"),
    ("Selecting a pet food for your pet, updated 2021", "WSAVA Global Nutrition Committee", "https://wsava.org/wp-content/uploads/2021/04/Selecting-a-pet-food-for-your-pet-updated-2021_WSAVA-Global-Nutrition-Toolkit.pdf"),
]

FOOD_RELATED = [
    ("how-much-to-feed-a-dog.html", "How much to feed a dog"),
    ("blog/is-my-dog-overweight.html", "Is my dog overweight?"),
    ("can-dogs-eat.html", "Can my dog eat this?"),
    ("care.html", "Everyday care"),
    ("games/snack-or-nope/", "Snack or Nope?"),
]

DENTAL_BODY = r"""
<h2>What the veterinary brochure actually asks you to do</h2>
<p>Brush the outside of the teeth, where the gum meets the tooth, with a toothpaste made for pets. The <a href="https://ebusiness.avma.org/files/productdownloads/petdentalcare_brochure.pdf" rel="noopener">AVMA's pet dental care brochure</a> calls regular brushing the single most effective thing you can do at home between professional cleanings. Daily is best. Several times a week can still be effective. Have a veterinarian look at the mouth at least once a year.</p>
<p>That brochure also says periodontal disease is the most common dental condition in dogs and cats, and that by three years of age a pet will very likely already have some early evidence, which gets worse if you do nothing. <a href="https://vcahospitals.com/know-your-pet/brushing-teeth-in-dogs" rel="noopener">VCA Animal Hospitals</a>, on a page reviewed by veterinary dentists, uses a different figure. It says it is estimated that over 80 percent of dogs over three have periodontal disease. Those are not the same sentence. One is "very likely, early signs, by age three." The other is an estimate of disease in dogs older than three. Use the AVMA line if you want the association's wording, and do not turn VCA's estimate into an AVMA statistic.</p>
<p>The disease starts as plaque, a film of bacteria. Plaque takes up minerals from saliva and hardens into tartar. Tartar you can see above the gum is the obvious part, and it can be scaled off. Plaque and tartar under the gum are what damage the jawbone and the tissues that hold the tooth in. The AVMA grades this from 0, a normal mouth, to 4, severe disease. Looking at the crowns is not enough once you are past the early stage, which is why the brochure says treatment is a full cleaning and that x rays may be needed to see bone loss.</p>
<div class="tablewrap"><table>
<thead><tr><th>Stage, from the AVMA brochure</th><th>What you can expect to find</th></tr></thead>
<tbody>
<tr><td>1</td><td>Tartar you can see, and gums that are slightly swollen and red.</td></tr>
<tr><td>2</td><td>Gums more swollen. Mild bone loss around the roots, and that loss shows on x rays, not in a glance at the tooth.</td></tr>
<tr><td>3</td><td>The mouth may not look much different from stage 2. The x rays show more bone loss.</td></tr>
<tr><td>4</td><td>Heavy tartar, gums that have receded, damaged teeth, and bone loss.</td></tr>
</tbody></table></div>
<p>The brochure also says other problems have been found in association with periodontal disease, including changes in the kidneys, the liver, and heart muscle. "Found in association" is not "this infection caused kidney failure in your dog." It is a reason to take the mouth seriously, and a reason not to invent a guarantee that brushing will protect the heart.</p>

<h2>How to teach the toothbrush without a fight</h2>
<p>VCA's brushing page is the clearest step through we found from a hospital group whose reviewers include veterinary dentists. The tone of the session matters more than the brand of brush. Pick a quiet moment. If the dog is small enough, hold them in your lap with the head facing away from you, so you can see the outer teeth and they are not staring down the brush. A larger dog can sit beside your chair. You want the outer surfaces. VCA says to stay there so you are less likely to be bitten, and so you are not poking the roof of the mouth.</p>
<p>Start with a finger or a soft cloth and a back and forth rub where the gum touches the tooth. Do a few teeth, not the whole mouth, the first times. Praise the dog the whole way through. When that is boring rather than scary, let them lick a little pet toothpaste off your finger. Then put a smear on the cloth. Then switch to a brush. A lot of people do better with a finger brush at the start. The right brush is the one that fits the mouth and your hand. VCA's warning on technique is simple. Go slowly. It is easy to jab the gum with the tip and teach the dog that this hurts.</p>
<p>Puppies learn this faster if you start before they have an opinion. An adult who has never been brushed can still learn it. VCA says it takes longer and is still worth doing. If the dog is already painful, stop. Scrubbing a stage 4 mouth at the kitchen sink is not the home care the brochure is describing. Book the cleaning.</p>

<h2>Human toothpaste, baking soda, and the products that promise to replace the brush</h2>
<p>Do not use your own toothpaste. VCA's reasons are specific. It is not made to be swallowed, and a dog will swallow it. Some formulas are high in sodium. Some contain xylitol, which is toxic to dogs. Our <a href="{R}can-dogs-eat.html">food table</a> covers xylitol as a food hazard. The same rule applies in a tube. Baking soda is a poor substitute. It is alkaline enough to upset the stomach if it is swallowed, and dogs generally hate the taste, so the session becomes a wrestling match. Pet toothpastes are flavored so the dog wants another lick. Poultry and malt flavors are common. You are not looking for minty foam.</p>
<p>How often is the place the two sources do not match, and you should see the gap instead of averaging it away. The AVMA brochure says daily brushing is best and that several times a week can be effective. VCA says dogs need their teeth brushed at least twice a day, and that three times a week is the minimum that helps keep plaque from hardening. If you manage once a day, you are doing what the AVMA brochure asks. If you manage twice, you are doing what VCA asks. Three careful sessions a week beat a plan you abandon. A plan you abandon because the dog screams does not count as either.</p>
<p>Chews, water additives, and "dental diets" are a separate question. The AVMA brochure says many products claim to help and not all of them do. Talk to your vet before you let a chew stand in for the brush. Brushing may reduce how often a dog needs a professional cleaning. The brochure says "may." It does not say a green chew cancels the anesthetic dental. Professional cleaning is how tartar under the gum gets removed, and how the x rays get taken. Home care is what happens in the weeks after, so the plaque does not walk straight back.</p>

<h2>What you can see, and what you should not scrub harder</h2>
<p>You can see tartar, red or swollen gums, gums that have pulled back, and teeth that look broken. You cannot see mild bone loss. That is the AVMA's point about stages 2 and 3. If the breath is rank and the gums bleed when you touch them, call the clinic and describe what you see. Do not buy a stiffer brush. A dog who drops food, paws at the mouth, or will not let you lift a lip may be painful. Pain is a reason to stop the lesson and let a vet look, not a reason to push through.</p>
<p>Small mouths are harder to brush well, and some breeds pile tartar faster than others. We are not going to quote a breed ranking, because the brochure does not give one. The practical version is the dog in your hand. If you cannot see the back teeth, ask the clinic to show you at the next visit, with your brush, for two minutes. That demonstration is worth more than a new gadget.</p>
<p>The rest of daily care, including how this fits next to food and weight, is on the <a href="{R}care.html#teeth">care page</a>. The warning signs that are not about teeth are on the <a href="{R}health.html">health page</a>. Brushing is general home care. It is not a treatment plan for a dog who already has a loose tooth.</p>
"""

DENTAL_FAQ = [
    ("Can I use my own toothpaste?",
     "No. VCA says human toothpaste is not made to be swallowed, some of it is high in sodium, and some of it contains xylitol, which is toxic to dogs. Use a pet toothpaste."),
    ("Is a dental chew enough?",
     "The AVMA brochure says brushing is the most effective home step, and that not every product with a dental claim actually works. Ask your vet before you drop the brush."),
    ("How often should I brush?",
     "The AVMA says daily is best and several times a week can still help. VCA aims at twice a day, with three times a week as a minimum. Once a day meets the AVMA brochure."),
    ("My dog hates having their mouth touched.",
     "Start with a cloth on a few outer teeth, then a lick of pet toothpaste, and keep the session short. If the mouth seems painful, stop and see a vet instead of forcing it."),
    ("Does brushing replace a veterinary cleaning?",
     "No. The AVMA says treatment of periodontal disease is a thorough cleaning, and x rays may be needed to see bone loss under the gum. Brushing is the care between those visits."),
]

DENTAL_SOURCES = [
    ("Pet dental care brochure (periodontal disease and home care)", "American Veterinary Medical Association", "https://ebusiness.avma.org/files/productdownloads/petdentalcare_brochure.pdf"),
    ("Brushing your dog's teeth", "VCA Animal Hospitals", "https://vcahospitals.com/know-your-pet/brushing-teeth-in-dogs"),
]

DENTAL_RELATED = [
    ("care.html#teeth", "Everyday care: teeth"),
    ("health.html", "Dog health basics"),
    ("can-dogs-eat.html", "Foods and xylitol"),
    ("how-much-to-feed-a-dog.html", "How much to feed a dog"),
    ("blog/how-to-read-a-dog-food-label.html", "How to read a dog food label"),
]

ADOPT_BODY = r"""
<h2>The clock the ASPCA actually published</h2>
<p>The <a href="https://www.aspca.org/adopt-pet/adoption-tips" rel="noopener">ASPCA's adoption tips</a> tell new owners to remember a clock they label the 3-3-3 guideline. Some animals settle fast. Some do not. The clock is a description of adjustment, not a medical protocol, and it is not a reason to wait on a veterinarian if the dog is injured or clearly ill.</p>
<div class="tablewrap"><table>
<thead><tr><th>Window</th><th>What the ASPCA says is happening</th><th>What they tell you to do</th></tr></thead>
<tbody>
<tr><td>First 3 days</td><td>The dog may be nervous and overwhelmed by new sounds, smells, people, and possibly other pets. Trust takes time.</td><td>Start a routine. Be patient. Stay calm and give clear direction, including boundaries. Give them time and space to watch the house. Do not force interactions with people or other pets.</td></tr>
<tr><td>Next 3 weeks</td><td>They decompress, start to settle, and a personality begins to show.</td><td>Basic training. Reward the behavior you want. Keep directions and boundaries calm and clear. Keep the routine. Spend time together. Book a veterinarian.</td></tr>
<tr><td>First 3 months</td><td>Trust keeps growing and the dog's real likes, dislikes, and fears show up as they join the household.</td><td>Learn those likes and fears. Keep training. Lock in the routine and the habits you actually want. The shelter bio was a short note, not a contract.</td></tr>
</tbody></table></div>
<p>Read the first column as a tendency. The ASPCA says outright that some pets walk in confidently and others need longer. A dog who hides under the bed on night two can be inside that first window. A dog who is bleeding, struggling to breathe, collapsing, or vomiting over and over is not "decompressing." Use the same emergency list as our <a href="{R}health.html">health page</a>, and call a vet or an emergency clinic. The adoption clock does not cover that.</p>

<h2>Before the dog comes through the door</h2>
<p>The same ASPCA page puts the setup work ahead of the welcome. Give the dog a dedicated quiet spot. They name a room, a crate, or a bed. One spot, not a tour of every sofa. Pet proof the house while you are still calm. Secure cords, windows, and doors. Pick up things that are tempting to chew. A gate is their suggestion for keeping a dog out of a room, and it is also the easiest way to give a new dog and a resident dog separate space.</p>
<p>They tell you to research your plants, because some are poisonous. We are not going to invent a plant list here. If you are unsure about a leaf, the ASPCA Animal Poison Control Center in the United States is (888) 426-4435, and a fee may apply. People food is a separate list, and it already lives on our <a href="{R}can-dogs-eat.html">food table</a>. Grapes, onions, xylitol, and chocolate do not become safe because the dog had a hard week.</p>
<p>Bowls for food and water, and a few toys, are the supplies they name. If another pet already lives with you, store that pet's toys away until the animals have adjusted. Toys are a common fight, and the ASPCA's point is that sharing is a skill they have not learned yet. Ask the shelter or foster what the dog has been eating, and keep that food for the first days if you can get a bag of it. A recipe change on top of a house change is two upheavals. When you do switch, do it the slow way described on our <a href="{R}care.html">care page</a>, and pick the new food with the <a href="{R}blog/how-to-read-a-dog-food-label.html">label guide</a> rather than the photograph on the front.</p>
<p>The page also says to set the dog up with a nearby veterinarian shortly after adoption, for checkups, vaccines, parasite prevention, and a plan for emergencies. The three week section repeats it in plainer words: do not forget the appointment. Which vaccines, and on what dates, depend on what the shelter already gave and on where you live. That schedule is the clinic's, and our <a href="{R}blog/dog-vaccine-schedule.html">vaccine page</a> explains the core and non core split in general terms. It is not a substitute for the record that came home in the folder.</p>
<p>On insurance, the ASPCA notes that many plans have a waiting period and do not cover preexisting conditions, so people who want a policy often look before a problem shows up. We are not recommending a company, and we do not have a fair price to quote. If you buy a policy, read the waiting period and the preexisting exclusion yourself. A policy you buy after the limp starts will not rewind.</p>

<h2>What the first days feel like, and the mistakes that make them worse</h2>
<p>A new dog is meeting your floor, your fridge, your other people, and maybe your other dog, all at once. The ASPCA's instruction for those days is a routine, patience, and clear boundaries, plus room to watch. That is a smaller program than most households plan. The welcome party, the trip to a busy pet store, and the off leash meetup with every dog on the block are forced interactions. Skip them. Two rules are enough to hold still: where the dog sleeps, and where the dog is supposed to toilet. Everything else can wait until the second week.</p>
<p>Training starts in the three week window, not as a boot camp on night one. The ASPCA lists basic training and rewarding the behavior you want. Keep it short, and use the <a href="{R}training.html">reward based approach</a> rather than a lecture about dominance. A dog who is still too rattled to eat is not ready for a long session. A dog who will take a treat in the kitchen can learn a hand target or a settle on a mat. That is plenty.</p>
<p>The shelter bio is a snapshot from a loud building. By the third month the ASPCA expects you to know the likes, the dislikes, and the fears, which may not match the paragraph you fell for online. A dog who was "fine with everything" in a kennel can be afraid of trash day. A dog who was shut down in the kennel can turn out to be silly. Update your picture of the dog. Do not spend three months trying to force the bio to come true.</p>
<p>If the dog is a puppy, a second clock is running. The <a href="{R}blog/puppy-socialization-window.html">socialization window</a> is about the first three months of life, and it is not the same claim as the adoption guideline. A 10 week old puppy needs careful, positive exposure to ordinary life. An adult who just left a shelter often needs the quiet version of the first three days. Do not copy a puppy class plan onto a scared adult, and do not lock a puppy in a bathroom for a month because you read that new dogs need decompression.</p>

<h2>When another dog already lives there</h2>
<p>Do not march the new dog up to the resident dog in the hallway and hope. The ASPCA's tips say not to force interactions with other pets in the first days, to give the new animal space to observe, and to keep the resident's toys separate. A gate, which they already suggest for limiting rooms, lets the dogs smell each other and still leave. Trade rooms once a day so each dog learns the other's scent on the sofa, without a face to face meeting you cannot interrupt.</p>
<p>The ASPCA's <a href="https://www.aspca.org/nyc/recursos-para-personas-que-hablan-espanol/preguntas-frecuentes-de-las-adopciones-en-la-ciudad-de" rel="noopener">New York adoption FAQ</a> goes one step earlier. It recommends that people bring the pets they already have and do the introduction in a neutral place before the new dog comes home. That page is published in Spanish on the ASPCA site. The advice is about their New York process, and it is still the clearest line they give us: meet on neutral ground first, if you can. A parking lot or a quiet street is neutral. Your kitchen, which already belongs to the first dog, is not.</p>
<p>When you do let them share space, keep the first sessions short and boring. Parallel walks, with a person per dog and enough distance that nobody is staring, are a calmer start than a wrestle on the rug. Watch the bodies, not your hopes. A loose wag and a play bow are a different message from a stiff stare over a toy. Our <a href="{R}behavior.html">behavior guide</a> and the <a href="{R}games/wag-signals/">Wag Signals game</a> use the RSPCA and ASPCA signal lists. If you see stiff bodies, growling, or one dog who cannot disengage, separate them and get help from the shelter's behavior staff or a qualified trainer before you "let them work it out." Working it out is how dogs get bitten.</p>
<p>Children need the same rule as visitors. The first days are for the household that actually lives there, in a calm version. A child who wants to hug a new dog's neck is a forced interaction. Show them how to toss a treat and then leave the dog alone. The dog's dedicated room is off limits when the dog goes there.</p>

<h2>The paperwork, the fee, and the option that is not adoption</h2>
<p>The ASPCA says there are nearly 5,000 animal shelters in the United States and more than 9,500 rescues. Fees differ by organization. They pay for veterinary care, spaying or neutering, vaccines, and food, and they keep the group able to take the next animal. A fee waived event is often aimed at animals people walk past, and the page names large dogs, seniors, and pets with medical needs. A lower fee does not mean a damaged dog. It means the group is trying to get that dog seen. Read the medical notes anyway.</p>
<p>Every group runs its own process. Some adopt the same day. Some take longer. The bio on a website is there so you can tell whether the dog might fit. The group is supposed to help you judge the match. Believe a foster who says the dog cannot live with cats. They have watched the dog for weeks. You have watched a photograph.</p>
<p>If you are not ready to adopt, the same page describes fostering. You keep an animal in your home for a while, the shelter frees a kennel, and the animal gets out of the building. Some dogs want a quiet house. Some are recovering from surgery. Fostering is still the three day problem in miniature. Set up the room before you agree.</p>
<p>Permanent identification belongs in the first veterinary visit, not in a junk drawer. Our <a href="{R}care.html#id">care page</a> covers microchips, including the UK rule. A collar with a current phone number matters the first week, because that is when a scared dog is most likely to slip a leash in a new yard. Check the gate before you check your messages.</p>
"""

ADOPT_FAQ = [
    ("Is the 3-3-3 guideline a rule every dog follows?",
     "No. The ASPCA says some pets adjust quickly and others need more time. It is a sketch of the first days, weeks, and months, not a deadline."),
    ("The new dog will not eat. Should I wait it out?",
     "A skipped meal can fit the overwhelmed first days. A dog who keeps vomiting, will not drink, or seems in pain needs a vet the same day. The adoption clock is not a medical plan."),
    ("Can we go to the dog park on day two?",
     "The ASPCA says not to force interactions with other pets in the first days. A dog park is a crowd of unfamiliar dogs. Wait until this dog is comfortable, and read body language before you try one calm dog."),
    ("When should training start?",
     "The ASPCA puts basic training and rewarding good behavior in the three week window. Keep the sessions short. Night one is for the sleeping spot and the toilet spot."),
    ("We already have a dog. How should they meet?",
     "Do not force a greeting in your hallway. The ASPCA says to keep toys separate, to give the new dog space, and, in its New York adoption FAQ, to introduce resident pets on neutral ground before the new dog comes home."),
]

ADOPT_SOURCES = [
    ("Adoption tips, including the 3-3-3 guideline", "ASPCA", "https://www.aspca.org/adopt-pet/adoption-tips"),
    ("New York adoption FAQ (introduction on neutral ground)", "ASPCA", "https://www.aspca.org/nyc/recursos-para-personas-que-hablan-espanol/preguntas-frecuentes-de-las-adopciones-en-la-ciudad-de"),
]

ADOPT_RELATED = [
    ("breeds.html", "Breed groups and choosing a dog"),
    ("care.html", "Everyday care"),
    ("training.html", "Reward based training"),
    ("behavior.html", "Dog behavior"),
    ("blog/puppy-socialization-window.html", "The puppy socialization window"),
    ("blog/dog-vaccine-schedule.html", "Dog vaccine schedule"),
    ("health.html", "When to call a vet"),
]

POSTS = [
    dict(slug="how-to-read-a-dog-food-label",
         title="How to Read a Dog Food Label | SnoutsWise",
         desc="How to read a dog food label: the AAFCO statement, the 95, 25, and 3 percent name rules, dry matter protein, and what premium does not mean.",
         h1="How to read a dog food label",
         lead="The sentence that matters on a dog food bag is the nutritional adequacy statement on the back, not the word premium on the front. Here is how to read the name, the ingredient list, the guaranteed analysis, and the calorie line, using the FDA's label guide, AAFCO's label rules, and the WSAVA nutrition sheet.",
         body=FOOD_BODY, faq=FOOD_FAQ, sources=FOOD_SOURCES, related=FOOD_RELATED,
         published="2026-12-09",
         figure=KIBBLE),
    dict(slug="how-to-brush-a-dogs-teeth",
         title="How to Brush a Dog's Teeth | SnoutsWise",
         desc="How to brush a dog's teeth: what the AVMA brochure says about periodontal disease, how VCA teaches the brush, and why human toothpaste is a bad idea.",
         h1="How to brush a dog's teeth",
         lead="Brush the outer teeth at the gumline with a pet toothpaste. The AVMA calls that the most effective home step between professional cleanings. Daily is their preference. Here is how to start, what not to put on the brush, and when the mouth needs a vet instead of a stiffer bristle.",
         body=DENTAL_BODY, faq=DENTAL_FAQ, sources=DENTAL_SOURCES, related=DENTAL_RELATED,
         published="2026-12-09",
         figure=ai("ai-dog-panting", "A golden retriever sitting on a porch with its mouth open and tongue out")),
    dict(slug="first-weeks-with-a-new-dog",
         title="First Weeks With a Newly Adopted Dog | SnoutsWise",
         desc="The first days, weeks, and months with a newly adopted dog, using the ASPCA's 3-3-3 guideline, setup steps, and how to handle a dog who already lives with you.",
         h1="The first weeks with a newly adopted dog",
         lead="The ASPCA's adoption guide sketches the first three days, three weeks, and three months after a dog comes home. It is a picture of adjustment, not a medical schedule. Here is what they actually tell you to set up, what to skip, and how to handle a dog who already lives in the house.",
         body=ADOPT_BODY, faq=ADOPT_FAQ, sources=ADOPT_SOURCES, related=ADOPT_RELATED,
         published="2026-12-09",
         figure=PUPPY),
]

def add_posts(post, page):
    for p in POSTS:
        post(page, p["slug"], p["title"], p["desc"], p["h1"], p["lead"], p["body"],
             faq=p["faq"], sources=p["sources"], related=p["related"], published=p["published"])

BLOG_INTRO = """
<section>
<p>This blog answers one dog question at a time, and the first paragraph is the answer. The rest is what the study or the guideline actually did, where it stops, and the link. We do not run a list of "amazing facts." If a number is on the page, it came from the document named under it.</p>
<p>The long guides are the pages to open when you want a method, not a single fact. <a href="{R}blog/how-to-read-a-dog-food-label.html">How to read a dog food label</a> walks the back of the bag, including the 95 percent, 25 percent, and 3 percent naming rules. <a href="{R}blog/how-to-brush-a-dogs-teeth.html">How to brush a dog's teeth</a> follows the AVMA dental brochure and a VCA teaching sequence, and it says where those two sources do not match. <a href="{R}blog/first-weeks-with-a-new-dog.html">The first weeks with a newly adopted dog</a> uses the ASPCA's adoption clock and the setup steps on the same page.</p>
<p>Shorter posts below each take one behavior or one health question. They link back to the <a href="{R}care.html">care</a>, <a href="{R}health.html">health</a>, <a href="{R}training.html">training</a>, and <a href="{R}behavior.html">behavior</a> guides when the question spills into daily life. If you are checking a snack in a hurry, the <a href="{R}can-dogs-eat.html">food table</a> is faster than scrolling this index.</p>
</section>
"""

# Insertions. anchor must occur once in the HTML file and, if py is set, once in that Python file.
# html uses {R}. The applicator replaces {R} only in HTML.
EXPANSIONS = []

def add_exp(files, anchor, html, where="before"):
    # anchor may be one string for every file, or a dict of file -> anchor
    if isinstance(anchor, str):
        anchor = {f: anchor for f in files}
    EXPANSIONS.append(dict(files=files, anchor=anchor, html=html, where=where))

add_exp(["about.html", "_content.py"], "<h2>Who runs this site</h2>", """
""" + PUPPY + """
<p class="meta">Updated 9 December 2026.</p>
<h2>Who this is for</h2>
<p>SnoutsWise is for people who live with a dog and want the document behind the advice. That includes someone bringing a dog home for the first time, someone who has had dogs for years and wants a specific claim checked, and a teacher who needs a sourced fact sheet rather than a cartoon worksheet with no references. It is not a veterinary clinic, and it is not a kennel club. We do not examine your dog, sell you a food, or place a breed.</p>
<p>If you need a decision today about a sick dog, call a veterinarian. The pages can tell you what a guideline says in general, and they can tell you the phone number for poison control in the United States. They cannot tell you whether the vomiting on your kitchen floor is the grape or the garbage or something else.</p>
<h2>How a claim gets onto a page</h2>
<p>A sentence with a number does not go up until someone on the editorial team has opened the document. For a peer reviewed paper that means the DOI resolves and the abstract, or the open full text, has been read. For a guideline it means the PDF or the association's own web page, not a retelling on another blog. The page then names that document and links it. We would rather drop a vivid detail than print a figure we cannot point to.</p>
<p>When two solid sources do not say the same thing, the page says so. The tooth brushing guide is the current example. The AVMA brochure says daily brushing is best and that several times a week can still help. A VCA page reviewed by veterinary dentists aims at twice a day. Both are linked. We do not average them into a fake compromise like "brush 1.5 times a day."</p>
<p>Drafting often starts with an AI writing tool. That draft is not the published page. A person checks the claims against the sources, cuts anything that arrived without a document, and rewrites the parts that sound like a template. We do not invent writers, clinic jobs, or a review board of veterinarians. The byline is the SnoutsWise editorial team, which is the site. The <a href="{R}editorial/">editorial policy</a> is the longer version of these rules, including what we refuse to cite.</p>
<h2>When pages change</h2>
<p>The date on a page moves when the words or the sources change. It does not move because the site was rebuilt, and it does not move because we wanted a fresher number in the sitemap. We do not promise a calendar such as "every page is reviewed each January." That would be a schedule we do not keep. We do revisit a page when the organization that wrote the guideline publishes a replacement, and when a reader sends a correction that names the page and a better source.</p>
<p>Health and behavior pages are the ones we watch most closely, because a stale vaccine interval or a stale poisoning warning can send someone the wrong way. A behavior study from 2014 can stay, with its date, if nobody has overturned it. Old is not the same as wrong. Undated is the problem.</p>
<h2>How to ask for a correction</h2>
<p>Email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a> or use the <a href="{R}contact.html">contact form</a>. The note that gets checked fastest includes three things: the page address, the sentence you think is wrong, and the document you want us to read instead. "This page is bad" does not give us anything to open. We read correction notes against the source. If you are right, we change the page and move the date. We do not publish your name. We also do not promise a personal reply to every note. The <a href="{R}contact.html">contact page</a> explains what we can and cannot answer.</p>
<h2>What the advertising does not do</h2>
<p>The site is free to read. It may show Google AdSense advertising. An ad for a food, a toy, or an insurance brand is not a SnoutsWise recommendation, and it does not change the sentence next to it. We do not take payment to mention a product, and we do not use affiliate links. If that ever changes, the <a href="{R}disclaimer.html">disclaimer</a> and the <a href="{R}privacy.html">privacy policy</a> will say so before the links go up. The <a href="{R}terms.html">terms</a> are the legal terms of use.</p>
<h2>Pictures</h2>
<p>Some pictures are licensed photographs, credited under the image and on the <a href="{R}credits/">credits page</a>. Most pictures on the blog are AI generated illustrations in a photo style, and the caption says so. An AI image is not evidence that a study happened, and it is not a photograph of a particular dog. The <a href="{R}image-policy/">image policy</a> is the full distinction.</p>
""")

add_exp(["editorial/index.html", "_content.py"], "<h2>Who the byline is</h2>", """
""" + ai("ai-dog-study", "A focused border collie sitting calmly on a plain mat in a bright room") + """
<p>Updated 9 December 2026. This page is the working rulebook. The <a href="{R}about.html">about page</a> is the shorter account of who the site is for.</p>
<h2>A claim, from document to sentence</h2>
<p>Here is the path a sentence has to survive. Someone opens the document. They write down what it counted, what it found, and what it refused to conclude. The published sentence uses those limits. If the document is a position statement, we say it is a position statement. If it is one study of 12 dogs of one breed, we do not promote it to "dogs do this."</p>
<p>The dog food label guide is a recent example of the kind of detail we want. The 95 percent, 25 percent, and 3 percent naming rules are in the FDA's label explainer and on AAFCO's current reading labels page, so the guide states them and links both. The dry matter arithmetic uses the FDA's own sample, 8 percent protein in a can at 75 percent moisture, rather than a round number we picked because it looked tidy. Where the FDA page we used is an archived copy, the guide says so, and it checks the same percentages against AAFCO's live consumer page.</p>
<p>The tooth brushing guide is the example we use when sources disagree. The AVMA brochure and a VCA page do not ask for the same number of brushings per day. Both stay in the article, with the wording each one actually used. We do not invent a middle number and attribute it to "experts."</p>
<h2>What a correction looks like when it works</h2>
<p>Write to the <a href="{R}contact.html">contact page</a> with the URL, the sentence, and the source. A note that says a link rotted, and includes the new address on the same organization's site, is enough. A note that says we misquoted a dose is urgent, and we pull the sentence until we have reread the manual. We do not publish the writer's name. We do not promise a reply the same day. We do change the page, and the date, when the document shows we were wrong.</p>
<p>We will not add a claim because it is popular, because an AI draft sounded confident, or because a company sent a fact sheet. A company page can be a source for what that company says about its own product. It is not a source for "this diet prevents disease" unless a real study is attached and we have read it.</p>
<h2>Updates</h2>
<p>The reviewed date moves when the words or the sources change. Rebuilding the site does not refresh it. We do not run a fake schedule that claims every URL was reread this morning. Health pages move first when a named organization replaces a guideline. A behavior paper stays, dated, until a better study overturns it or we find we overstated the one we have.</p>
""")

add_exp(["contact.html", "_content.py"], "<form class=\"card\"", """
""" + ai("ai-dog-living-room", "A shaggy terrier mix lying on a woven rug in a sunlit living room and looking at the camera") + """
<p class="meta">Updated 9 December 2026.</p>
<h2>What we can help with</h2>
<p>We read notes about the site. The useful ones are corrections, broken source links, a missing credit on a photograph, and suggestions for a question we have not answered yet. A correction lands faster when you include the page address, the sentence, and the document you want us to open. That is the whole assignment. You do not need to write an essay.</p>
<p>We cannot tell you what is wrong with your dog, which dose to give, or whether the food in your cupboard is right for a dog with a disease. Those questions need a veterinarian who can examine the animal. If the dog may have been poisoned, or is struggling to breathe, collapsing, or in severe pain, call your vet or an emergency clinic now. In the United States the ASPCA Animal Poison Control Center is (888) 426-4435. Do not wait for an email back from a website.</p>
<h2>What happens to the message</h2>
<p>The form below is delivered by FormSubmit to the SnoutsWise inbox. We use your name, email, and message to read the note and, when we can, to reply or to fix the page. We do not add you to a mailing list, and we do not sell the address. The <a href="{R}privacy.html">privacy policy</a> is the full account of that form, of analytics, and of advertising cookies.</p>
<p>We do not promise a personal reply to every note. Corrections that name a page and a source get checked against the document. A general "love the site" note may not get an answer, and that is not a slight. If we change a page because of your note, the date on that page moves. We will not print your name unless you ask us to.</p>
<h2>Where to look before you write</h2>
<p>Food questions usually start at the <a href="{R}can-dogs-eat.html">Can my dog eat this?</a> table. A bag of dog food is the <a href="{R}blog/how-to-read-a-dog-food-label.html">label guide</a>. A new dog in the house is the <a href="{R}blog/first-weeks-with-a-new-dog.html">first weeks guide</a>. If you are writing about a picture, the <a href="{R}image-policy/">image policy</a> and the <a href="{R}credits/">credits</a> show how we separate AI illustrations from licensed photographs. The rules for sources are on the <a href="{R}editorial/">editorial policy</a>.</p>
""")

add_exp(["privacy.html", "_content.py"], "<h2>Who we are</h2>", """
""" + BEAGLE + """
<h2>In plain language</h2>
<p>You can read SnoutsWise without an account. We do not ask you to register, and we do not run a shop. If you send the contact form, we receive your name, email, the topic you picked, and the message, through FormSubmit, and we use them to read what you sent. If you only browse, the main things that happen are technical. GitHub Pages, which hosts the site, may log the usual server data. The fonts load from Google. Cloudflare Web Analytics counts visits without cookies.</p>
<p>Google Analytics does not load unless you click Accept on the banner. If you decline, or if you ignore the banner, it stays off. Advertising, if it is showing, is Google AdSense. The sections below say what those cookies are and how to opt out. This plain language box does not replace the detail under it. If the two ever seem to disagree, the longer sections govern, and we should fix the box. Email us if you spot that.</p>
""")

add_exp(["disclaimer.html", "_content.py"], "<h2>Accuracy</h2>", """
""" + RECOVERY + """
<h2>How to use the tools without fooling yourself</h2>
<p>The food table, the age calculator, the feeding calculator, and the chocolate estimator are general arithmetic plus a published reference. They do not know your dog. The chocolate page uses methylxanthine figures from the Merck Veterinary Manual so you can give a vet a type, an amount, and a weight. It still wants you to call. A "mild" result on a calculator is not an all clear, because the wrapper can be wrong and some dogs react earlier than the textbook range.</p>
<p>The food table sorts items into Safe, Caution, and Toxic from the sources named on each row. A Caution row is not permission to feed a large amount. A Safe row is not a meal plan. If your dog has a disease, a food allergy, or a surgery coming up, the table is the wrong tool. The clinic that knows the dog is the right one.</p>
<p>Breed pages describe what kennel clubs say a group was developed to do. They are not a guarantee about the dog you are about to adopt. The <a href="{R}blog/first-weeks-with-a-new-dog.html">first weeks guide</a> is about settling a dog into a house. It is not a diagnosis of behavior problems, and it tells you to get help if dogs in the same home are stiff, growling, or unable to disengage.</p>
<p>Nothing on the site is a substitute for a license. We are not your veterinarian, your trainer of record, or your lawyer. If a sentence and your vet disagree about your dog, follow your vet. Then tell us if you think we misread a guideline, and include the source. That is a correction, and the <a href="{R}contact.html">contact page</a> is where it goes.</p>
""")

add_exp(["image-policy/index.html", "_content.py"], "<h2>Two kinds of pictures</h2>", """
""" + ai("ai-dog-color-field", "A golden retriever standing in a wildflower meadow full of blue and yellow flowers") + """
<p>The picture above is the first kind. The caption says it is an AI generated image, made for SnoutsWise, and that it is an illustration in a photo style rather than a photograph of a real event. If a caption does not say that, you are looking at the second kind: a licensed photograph with the photographer, the licence, and a Wikimedia Commons link. Both kinds are easy to tell apart if you read the line under the picture. We put that line there so a reader in a hurry does not treat a generated retriever as evidence.</p>
<h2>What an AI image is not allowed to do</h2>
<p>It cannot prove that a study happened. It cannot stand in for a dog who was in a paper. It cannot show a real person, a real brand, a real clinic, or any text. We do not use one as a "photo of the experiment." When a post needs the reader to see a real animal, we use a Commons photograph that passed the licence check, or we use no photograph.</p>
<p>The food label guide uses a Commons photo of a measuring cup of kibble, credited to carterse under CC BY-SA 2.0. The tooth brushing guide uses an AI image of a dog with its mouth open, and the caption says so, because we do not have a licensed close up of someone brushing a dog's teeth that met our licence rules. The illustration shows an open mouth. It does not show a dental procedure, and it should not be read as one.</p>
<h2>If a credit looks wrong</h2>
<p>The <a href="{R}credits/">credits page</a> lists every licensed photograph with the file we opened on Wikimedia Commons, the author, and the licence. We checked those file pages before use, and we only take CC BY, CC BY-SA, or public domain. If you are the photographer and the credit is wrong, or if a file's licence has changed, write through the <a href="{R}contact.html">contact page</a> with the page address and the Commons file. We will correct the caption or remove the picture. We do not argue with the person who holds the rights.</p>
""")

add_exp(["games/index.html", "_games.py"], '<div class="grid gamegrid">', """
<p>These three games are short on purpose. Each one drills a fact we already publish in a longer page, and the fact card at the end of a round names the source instead of cheering a score. They are not a vet visit, and they are not a full course. A child can play them. An adult who has been guessing about grapes, or about a stiff tail, can play them too and then read the page the card links.</p>
<p>Snack or Nope? pulls foods from the same list as the <a href="{R}can-dogs-eat.html">Can my dog eat this?</a> table. The verdicts are Safe, Caution, and Toxic, and the reasons cite the ASPCA, the American Kennel Club, the Merck Veterinary Manual, or Cornell, depending on the row. If your dog has already eaten something, stop playing and use the table, or the <a href="{R}blog/dog-ate-chocolate.html">chocolate estimator</a> if it was chocolate, and call a vet. The game will still be here later.</p>
<p>Wag Signals uses the body language lists from the RSPCA and from ASPCApro, the same signals written up on the <a href="{R}behavior.html">behavior guide</a>. The cartoons are original drawings, not photographs of a dog in trouble. A real dog mixes signals. The game's job is to make you look at ears, eyes, mouth, body, and tail before you decide the dog is "fine."</p>
<p>Fetch Spotter is a timing game with a color lesson attached. Dogs pick out yellow and blue more easily than red against grass, which is the point of <a href="{R}blog/can-dogs-see-color.html">Can dogs see color?</a>. The score is about your throw. The fact card is about their eyes. None of the games ask for an account. A best score stays in this browser only, which the privacy page explains under games.</p>
""")

add_exp(["games/snack-or-nope/index.html", "_games.py"],
        "Cornell University.</p></section>",
        """
""" + ai("ai-dog-chocolate-kitchen", "A chocolate Labrador sniffing at an open box of chocolates spilled on a kitchen floor") + """
<h2>How to use the round after you miss one</h2>
<p>A miss is the point of the game. The fact card names the food, the verdict, and the organization the row came from, then links the full entry. Open that entry before you argue with the card. Grapes and raisins are the miss we see most often from adults, because a grape feels like a healthy snack. The ASPCA lists them with the foods to keep away from dogs. Xylitol is the miss from people who read "sugar free" as harmless. It is in some peanut butters, toothpastes, and gums, and it is toxic. Chocolate depends on the type and the dog's weight, which is why the card is not the whole answer and the <a href="{R}blog/dog-ate-chocolate.html">estimator</a> exists.</p>
<p>Caution is the category people want to round up to Safe. A caution food is not usually a poison, and it can still cause trouble in a large amount or in the wrong form. Cooked bones, fatty scraps, and seasoned meat sit in that kind of trouble. If you only remember the red Toxic button, you will walk past the foods that cause the Tuesday night diarrhea.</p>
<p>Play it as a household drill, not as a party trick. Ten foods, then the table, then stop. Do not use a high score to decide that the dog can share your plate. The plate is how dogs get the foods the game just marked Toxic. If a dog has already eaten something on the red list, the game is over. Call your vet or, in the United States, the ASPCA Animal Poison Control Center at (888) 426-4435.</p>
""",
        where="after")

add_exp(["games/wag-signals/index.html", "_games.py"],
        "dog behavior explained</a>.</p></section>",
        """
""" + PLAY + """
<h2>What the cartoons leave out</h2>
<p>Each round freezes one dog in one pose. A real dog is a sequence. A play bow that collapses into a freeze is not the same message as a play bow that bounces back up. The RSPCA and ASPCApro lists used in the cards are there so you learn the pieces: a loose body and a soft mouth, a bow with the chest down, a tucked tail with a yawn and a lip lick, a stiff body with a hard tail. The <a href="{R}behavior.html">behavior guide</a> puts those pieces back into a whole animal.</p>
<p>The mistake the game is built to catch is reading the tail alone. ASPCApro's materials, which the cards cite, make the point that a wag is not automatically friendly. Speed, height, and stiffness change the meaning. A fast stiff wag over a still body is a different dog from a loose wag with a wiggling rear. If you only tap "happy" whenever you see motion at the back end, you will miss the warning rounds on purpose.</p>
<p>Use the game, then go look at a dog you know when nothing is happening. Note the ears at rest, not the ears in the cartoon. When you meet a dog you do not know, the practical rule from the same sources is to give space if the body is stiff, the hair is up, or the teeth are showing. Do not reach over the head to prove you are friendly. Children can play the eight rounds. They should not then practice on a strange dog at the park. That practice is how people get bitten. If a dog in your house is growling over food or freezing when people pass the bowl, stop the game and read the <a href="{R}blog/why-does-my-dog-stare-at-me.html">staring guide</a>, then get a qualified person to look at the real dog.</p>
""",
        where="after")

add_exp(["games/fetch-spotter/index.html", "_games.py"],
        "Can dogs see color?</a></p></section>",
        """
""" + DALMATIAN + """
<h2>Why the red ball is the lesson</h2>
<p>The throw is a toy. The color switch is the lesson. Dogs have two cone types. Most people have three. The <a href="{R}blog/can-dogs-see-color.html">color vision article</a> goes through the studies, including Neitz, Geist, and Jacobs in 1989. The practical result the American Kennel Club draws is that yellow and blue, and mixes of those, are the colors dogs pick out, and that red and orange toys disappear against green grass. Fetch Spotter lets you feel that as a score. It is not a vision test of your dog.</p>
<p>If you buy one toy after this game, make it blue or yellow, and then watch what your own dog does in your own yard. Grass, dirt, and a brown rug are different backgrounds. A red ball on a wooden floor is not the same problem as a red ball in a lawn. The AKC point is about the grass case. Do not promote it into "dogs cannot see red objects indoors."</p>
<p>The fact cards also mention a play bow and panting, because the ASPCApro notes attached to the game include them. A play bow is an invitation. Panting is cooling, and paw sweat is a small extra, not a substitute. Both of those ideas have their own pages, <a href="{R}behavior.html">behavior</a> and <a href="{R}blog/why-do-dogs-pant.html">why dogs pant</a>. The timing bar is just a game. Missing the flag does not mean anything about your dog. If the red ball scores like the yellow one, that is your timing, not a vision test. A lucky stop still lands near the flag. Play the red round again and read the card. The score is forgettable. The reason a red toy vanishes on grass is the part worth keeping, and it is explained properly in the color article, not by another five throws.</p>
""",
        where="after")

add_exp(["teachers/dog-needs-worksheet.html", "_edu.py"],
        {"teachers/dog-needs-worksheet.html": '<aside class="card"><h2>NGSS connection</h2>',
         "_edu.py": '""" + ngss_box(["K-LS1-1"])'},
        """
""" + BEAGLE + """
<section class="noprint">
<h2>How to teach this sheet</h2>
<p>This is a ten minute sheet for kindergarten through grade 2, tied to NGSS K-LS1-1, the performance expectation about patterns in what plants and animals need to survive. The standard text is quoted from nextgenscience.org in the box above the printables. One worksheet does not assess the whole expectation. It gives children a dog shaped example of food, water, and a place to rest, and a reason to say that a hat and a video game are not needs.</p>
<p>Read the three circled needs out loud before they mark the page. Then ask what a plant needs that a dog does not. That comparison is the extension already listed on the <a href="{R}teachers/">teachers hub</a>, and it is the part that stops the lesson being "dogs are cute." Children often circle the hat because the drawing looks dressed. Treat that as a classification miss, not as a behavior problem. Part 3 is the one that needs you. Grapes, chocolate, and onion are on the ASPCA list of foods to keep away from pets. A plain carrot, and a plain apple slice with no seeds, are treats the American Kennel Club describes as acceptable in moderation. If a child marks the apple as unsafe because their family avoids fruit, talk about the dog's list, not the family's diet.</p>
<p>Do not let the class feed a real dog during this lesson. The sheet is paper. If you want a louder version, play <a href="{R}games/snack-or-nope/">Snack or Nope?</a> on the board after the pencils are down, and stop when the fact cards start repeating. The answer key stays on the page so a substitute can run it without a separate file.</p>
</section>
""")

add_exp(["teachers/dog-senses-fact-sheet.html", "_edu.py"],
        {"teachers/dog-senses-fact-sheet.html": '<aside class="card"><h2>NGSS connection</h2>',
         "_edu.py": '""" + ngss_box(["4-LS1-2"])'},
        """
""" + ai("ai-dog-eye-closeup", "Close up of a dog's amber eye, ear and fur texture") + """
<section class="noprint">
<h2>How to teach this sheet</h2>
<p>Grades 3 to 5, built around NGSS 4-LS1-2: animals take in information through senses, the brain processes it, and the body responds. The fact sheet gives two senses children can model without a lab. Sight is the cone cell story, two kinds in a dog and three in most people, from Neitz, Geist, and Jacobs 1989, which is summarized on our <a href="{R}research/">research page</a>. The response half is body language, so the model is not only "the eye sees the ball" but "the dog bows, or freezes, or runs."</p>
<p>The quiz item that asks for eyes, then brain, then legs is the one to walk through on the board. Children will write "the dog just knows." Send them back to the three boxes in the standard: sense, process, response. A common miss is "dogs see in black and white." The American Kennel Club's explainer, which the sheet cites, says they pick out yellow and blue. Red against grass is the hard case, which is why <a href="{R}games/fetch-spotter/">Fetch Spotter</a> is the game version and <a href="{R}blog/can-dogs-see-color.html">the color article</a> is the reading for anyone who wants the studies.</p>
<p>If you demonstrate with a real dog, do not ask children to approach a dog they do not know, and do not use a dog who is stiff or hiding. A film of a play bow is enough. The sheet is about a model of information, not about proving you can touch a strange animal.</p>
</section>
""")

add_exp(["teachers/dog-traits-worksheet.html", "_edu.py"],
        {"teachers/dog-traits-worksheet.html": '<aside class="card"><h2>NGSS connection</h2>',
         "_edu.py": '""" + ngss_box(["3-LS3-1", "MS-LS4-5"])'},
        """
""" + SCOTTIE + """
<section class="noprint">
<h2>How to teach this sheet</h2>
<p>Part A is for grades 3 to 5 and NGSS 3-LS3-1, inherited traits and variation in a group. The puppies in the table are not a real litter we measured. They are a made up data set so a class can practice comparing parents and offspring without us inventing a kennel. Say that out loud. Children should be allowed to notice that one puppy does not match a parent on every row. That mismatch is the variation the standard is about. If someone decides the odd puppy is "wrong," they have missed the point.</p>
<p>Part B is for grades 6 to 8 and NGSS MS-LS4-5, technologies and practices people use to influence inherited traits. Selective breeding of dogs is the example, and the <a href="{R}breeds.html">breed groups page</a> is the reading. The American Kennel Club and The Royal Kennel Club sort breeds by the work people bred them for. That is history and a club's classification. It is not a promise about a mixed breed dog in a shelter. Push back if a student writes that every herding dog must herd, or that a mixed breed has no traits worth describing. The group is a clue to exercise and training needs, which the breed page says in those words.</p>
<p>Do not add a moral about "good" and "bad" breeds. The sheet does not support one, and neither does the source material. If the class wants a modern argument, send them to the section on mixed breeds and rescue dogs, and ask what a foster's notes can tell you that a group label cannot.</p>
</section>
""")

# Hub intros, 150 to 300 words, inserted before the existing first section.
add_exp(["teachers/index.html", "_edu.py"],
        "<section class=\"card\"><h2>Printables (free, no sign up)</h2>",
        """
<p>These pages are classroom handouts, not a curriculum you have to buy and not a student account you have to create. Each printable has the sheet, an answer key, and the NGSS performance expectation it was written toward, with the standard's own wording linked from nextgenscience.org. One sheet does not fully assess an expectation. The note on every page says that, and it is there so a specialist walking through does not think we claimed a whole unit.</p>
<p>The kindergarten sheet is about needs, food and water and a place to rest, plus a short safe or not safe food check grounded in the ASPCA and the American Kennel Club. The grades 3 to 5 fact sheet is dog vision and body language, so a class can draw the path from a sense to a brain to a response. The grades 3 to 8 traits sheet uses a made up litter for the inheritance table, and we say it is made up, then asks older students how people shaped breeds for work. The breed groups guide is the reading for that second half.</p>
<p>The three <a href="{R}games/">games</a> are optional warmups, about five to ten minutes, with no login. Best scores stay on the device. If you would rather skip games, the sheets still stand. Older students who want the papers behind the sentences should start at the <a href="{R}research/">research page</a>, then open the DOI, not stop at our summary.</p>
""")

add_exp(["research/index.html", "_edu.py"],
        "<section class=\"card\"><h2>Peer reviewed papers</h2>",
        """
<p>This page is a short shelf, not a bibliography of everything we have ever linked. The five papers below are ones several of the main guides lean on, and each DOI was opened and checked against the Crossref record. The note under the list says that check was done on 9 October 2026. Later articles cite their own studies at the bottom of the article. If a paper is not on this shelf, look at the article that uses it. We would rather keep this list small and accurate than paste every DOI on the site into one page and let it rot.</p>
<p>A summary here is our plain language reading of the abstract, or of the open text when we had it. It is not a substitute for the paper. Students who need method and sample size should open the DOI. The questions worth asking are the ones we ask ourselves. How many dogs, of which breeds, doing what task, and what did the authors refuse to conclude? A result in Labrador retrievers is not a result in every dog. The diet restriction paper and the dog aging clock are both Labrador work, and the pages that use them say so.</p>
<p>The guidelines under the papers are position statements and charts from veterinary groups. They are not the same kind of document as a journal article, and we do not pretend they are. The <a href="{R}editorial/">editorial policy</a> explains which documents we will cite. New long guides since this shelf was first built, including the <a href="{R}blog/how-to-read-a-dog-food-label.html">dog food label guide</a> and the <a href="{R}blog/how-to-brush-a-dogs-teeth.html">tooth brushing guide</a>, rely on FDA, AAFCO, WSAVA, and AVMA pages that are linked from those guides. They are not duplicated in full here.</p>
""")

add_exp(["breeds.html", "_content.py"],
        '<nav class="jump" aria-label="On this page"><b>Jump to:</b> <a href="#akc">',
        """
<p>Use this page when you are trying to translate a kennel club label into a life, not when you want a ranked list of best breeds. The American Kennel Club and The Royal Kennel Club do not sort breeds by how easy they are. They sort them by the work people developed them to do. A sporting dog, a sighthound, and a livestock guardian can look similarly "dog shaped" on a sofa and still need completely different days. The tables below are the clubs' own groupings, with the examples those clubs publish, not a private ranking.</p>
<p>Two limits matter before you fall for a group. First, a group is a tendency. The clubs say so in their own way, and any one dog can sit outside it. Second, a mixed breed dog, or a dog whose papers are a guess, is not helped by forcing them into the nearest group. The notes from a foster, about this dog with people, children, other dogs, and time alone, beat a theory about a grandparent. If you are about to bring a dog home, the practical sequence is on <a href="{R}blog/first-weeks-with-a-new-dog.html">the first weeks with a newly adopted dog</a>, and the daily care that follows is on the <a href="{R}care.html">care guide</a>. Read the group pages to set your expectations for exercise and company. Read the dog in front of you to decide.</p>
""")

add_exp(["care.html", "_content.py"],
        '<nav class="jump" aria-label="On this page"><b>Jump to:</b> <a href="#feeding">',
        """
<p>This is the daily practice page: food, weight, exercise, teeth, coat, identification, heat, and the things in a house that hurt dogs. It is written as general guidance from veterinary and welfare sources, not as a plan for a dog with a disease. If your dog is ill, the clinic wins every argument with this page.</p>
<p>Two jobs on this list now have their own long guides, because a paragraph was not enough. Reading the bag, including which words are regulated and which words are advertising, is <a href="{R}blog/how-to-read-a-dog-food-label.html">how to read a dog food label</a>. The cup you then pour is the <a href="{R}how-much-to-feed-a-dog.html">feeding calculator</a>, checked against body condition rather than against the photograph of a fit dog on the sack. Teeth are the other job people postpone. The AVMA's home care advice, the step by step start, and the reasons not to use human toothpaste are in <a href="{R}blog/how-to-brush-a-dogs-teeth.html">how to brush a dog's teeth</a>. The short version remains in the teeth section below so you can see it beside the rest of the day.</p>
<p>Heat and household poisons are the sections to read before a holiday weekend, not after. The food table linked from the hazards section is the lookup when someone is holding a grape. The first weeks after adoption, which are a different problem from routine care, are covered in <a href="{R}blog/first-weeks-with-a-new-dog.html">the new dog guide</a>.</p>
""")

add_exp(["health.html", "_content.py"],
        '<nav class="jump" aria-label="On this page"><b>Jump to:</b> <a href="#vitals">',
        """
<p>Start here when you want a number you can compare with the dog asleep on the rug. Resting temperature, heart rate, and breathing rate on this page come from the Merck Veterinary Manual's table of normal values, and the page says so next to the figures. They are population ranges. A sighthound and a toy dog do not share one pulse. Learn your own dog's resting numbers on a dull afternoon, and you will notice a change faster than any chart will.</p>
<p>The emergency list is the other reason this page exists. Trouble breathing, collapse, a seizure, repeated vomiting, a swollen hard belly, heavy bleeding, or a possible poison are not "watch and wait" items. The United States poison line is on the page. Outside the United States, the instruction is your own emergency vet, not a website. Vaccine timing is summarized from AAHA and then sent to the <a href="{R}blog/dog-vaccine-schedule.html">vaccine article</a> so this page does not pretend one schedule fits every county.</p>
<p>Teeth sit on both the care page and this one because periodontal disease is a health problem, not a grooming preference. The longer how to, including where the AVMA brochure and a VCA dental page do not ask for the same brushing frequency, is <a href="{R}blog/how-to-brush-a-dogs-teeth.html">how to brush a dog's teeth</a>. Weight, the other slow problem, uses the body condition score rather than the scale alone.</p>
""")

add_exp(["training.html", "_content.py"],
        '<nav class="jump" aria-label="On this page"><b>Jump to:</b> <a href="#why">',
        """
<p>This page is about reward based training as veterinary behavior specialists describe it, not about a set of tricks to show visitors. The American Veterinary Society of Animal Behavior's 2021 statement is the spine. Reward based methods come out ahead of aversive ones on effectiveness in the studies they review, and aversive methods are linked with stress during the session and with later behavior problems in owner surveys. Surveys do not prove that the collar caused the bite. AVSAB's point is that the pattern does not look like a method that fixes problems.</p>
<p>The skills section is deliberately small. A dog who can sit, come when it matters, settle on a mat, and be alone for a short time is safer than a dog with a long list of party tricks. If the dog arrived this month, do not start with a boot camp. The <a href="{R}blog/first-weeks-with-a-new-dog.html">first weeks guide</a> follows the ASPCA's adoption clock, and it puts short reward based sessions in the three week window, after the dog is eating and sleeping. Punishment in the first frightened days teaches the dog that you are one more unpredictable thing.</p>
<p>If you are choosing a trainer, ask what they do when the dog gets it wrong. If the answer is a shock, a yank, or an "alpha" rollover, that is the method AVSAB is arguing against, whatever the website calls it. The <a href="{R}blog/alpha-dog-myth.html">dominance explainer</a> is the history of that idea. The <a href="{R}behavior.html">behavior page</a> is where to go when the problem is fear, guarding, or aggression rather than a missed sit.</p>
""")

add_exp(["behavior.html", "_content.py"],
        '<nav class="jump" aria-label="On this page"><b>Jump to:</b> <a href="#stress">',
        """
<p>Most of what people call a dog being stubborn is a dog being readable, if you look at the whole body. This page collects the stress signals researchers have actually recorded, the early socialization window from AVSAB, the reasons the dominance model fails, and a cautious approach to problems such as guarding and separation distress. It will not diagnose your dog. Aggression, bites, and panic when left alone need a veterinarian and, often, a qualified behavior professional. A website that promises a fix in a weekend is selling you a story.</p>
<p>The stress table is the part to learn before you need it. A yawn, a lip lick, and a raised paw mean one thing in a training session and another thing at the dinner table. Context is the job. The <a href="{R}games/wag-signals/">Wag Signals game</a> drills the pieces with cartoons. Come back here for the live animal, because a cartoon cannot show a play bow that turns into a freeze.</p>
<p>If the dog is new to the house, read <a href="{R}blog/first-weeks-with-a-new-dog.html">the first weeks guide</a> before you decide the dog "has issues." The ASPCA's adoption clock expects nervousness in the first days and a clearer personality over the first weeks. A stiff greeting with a resident dog is not something to let them sort out. Separate them. Fear of being alone has its own article, <a href="{R}blog/dog-separation-anxiety-what-helps.html">what helps with separation distress</a>, and it is not the same problem as a puppy who has not been taught to settle.</p>
""")

add_exp(["index.html", "_content.py"],
        '<section class="card"><h2>Quick facts</h2>',
        """
<h2>Long guides</h2>
<div class="grid">
<a class="tile" href="{R}blog/how-to-read-a-dog-food-label.html"><h3>How to read a dog food label</h3><p>The AAFCO statement, the 95, 25, and 3 percent naming rules, and how to compare canned and dry protein without the water fooling you.</p></a>
<a class="tile" href="{R}blog/how-to-brush-a-dogs-teeth.html"><h3>How to brush a dog's teeth</h3><p>What the AVMA brochure says to do at home, how to start without a fight, and why your toothpaste stays in your drawer.</p></a>
<a class="tile" href="{R}blog/first-weeks-with-a-new-dog.html"><h3>First weeks with a new dog</h3><p>The ASPCA's three day, three week, and three month sketch, plus how to set up the house when a dog already lives there.</p></a>
</div>
""")

# Blog index intro is prepended in blog(); also inserted into the HTML file.
# Anchor is the first article card.
add_exp(["blog/index.html"],
        '<article class="card blogcard">',
        BLOG_INTRO + """
<article class="card blogcard"><img class="thumb" src="../img/kibble-measuring-cup-450.webp" width="320" height="180" alt="A steel measuring cup filled with dry dog kibble" loading="lazy" decoding="async"> <a href="/image-policy/" class="image-policy-link">Image policy</a><h2><a href="../blog/how-to-read-a-dog-food-label.html">How to read a dog food label</a></h2><p>The back of the bag, not the word premium: AAFCO's adequacy statement, the naming rules, and dry matter protein, with FDA, AAFCO, and WSAVA as the sources.</p><p class="meta">Published 9 December 2026</p></article>
<article class="card blogcard"><img class="thumb" src="../img/ai-dog-panting.webp" width="320" height="180" alt="A golden retriever sitting on a porch with its mouth open and tongue out" loading="lazy" decoding="async"> <a href="/image-policy/" class="image-policy-link">Image policy</a><h2><a href="../blog/how-to-brush-a-dogs-teeth.html">How to brush a dog's teeth</a></h2><p>The AVMA brochure on periodontal disease and home brushing, the VCA teaching steps, and the toothpaste you should not borrow.</p><p class="meta">Published 9 December 2026</p></article>
<article class="card blogcard"><img class="thumb" src="../img/golden-retriever-puppy-450.webp" width="320" height="180" alt="A fluffy golden retriever puppy resting its chin and paws on a green wooden step" loading="lazy" decoding="async"> <a href="/image-policy/" class="image-policy-link">Image policy</a><h2><a href="../blog/first-weeks-with-a-new-dog.html">The first weeks with a newly adopted dog</a></h2><p>The ASPCA's 3-3-3 adoption clock, what to set up before the dog arrives, and how to handle a dog who already lives in the house.</p><p class="meta">Published 9 December 2026</p></article>
""")
