import os

EDU = """
## Teachers and research
- [Dog science for teachers]({u}teachers/): free printable worksheets and fact sheets with answer keys, lesson ideas by grade band (NGSS K-LS1-1, 3-LS3-1, 4-LS1-2, MS-LS4-5), vocabulary and classroom games; no sign up
- [Worksheet: What does a dog need? (K to 2)]({u}teachers/dog-needs-worksheet.html)
- [Fact sheet: Dog senses and body language (grades 3 to 5)]({u}teachers/dog-senses-fact-sheet.html)
- [Worksheet: Traits, breeds and selective breeding (grades 3 to 8)]({u}teachers/dog-traits-worksheet.html)
- [Research behind SnoutsWise]({u}research/): peer reviewed papers with DOIs and veterinary guidelines used across the site
"""


def text(u, name, legal):
    return _text(u, name, legal).replace("\n## Blog\n", ("" if os.environ.get("SW_NO_EDU") else EDU.format(u=u)) + "\n## Blog\n", 1)


def _text(u, name, legal):
    return f"""# {name}

> {name} is a free, independent, sourced dog lookup site. It answers narrow questions with one structured page per entity: breed fact tables from AKC Attributes, can-dogs-eat food pages cited to the ASPCA and veterinary sources, and dog-years-by-age pages from Wang et al. 2020, plus care, health, training and behavior guides. Every page lists its sources. Ownership and legal details are on the terms and privacy pages.

The content is general education, not veterinary advice; readers are told to contact a vet for individual dogs and emergencies.

## Lookups
- [Breed fact lookups]({u}breeds/): one page per breed with a consistent AKC Attribute table (height, weight, life expectancy, popularity)
- [Can dogs eat this? hub]({u}can-dogs-eat.html): searchable verdicts for about 70 foods; each food also has its own /can-dogs-eat/ page with ASPCA or veterinary sources and a vet disclaimer
- [Dog years by age]({u}dog-years/): one page per age 1 to 16 using human age = 16 ln(dog age) + 31 (Wang et al., 2020)
- [Dog age calculator]({u}dog-age-calculator.html): interactive converter with months, same formula
- [How much to feed a dog]({u}how-much-to-feed-a-dog.html): RER calorie calculator and charts
- [Chocolate dose estimator]({u}blog/dog-ate-chocolate.html): methylxanthine dose by chocolate type and dog weight (Merck)

## Guides
- [Dog breeds and breed groups]({u}breeds.html): the seven AKC groups and seven Royal Kennel Club groups compared, and a checklist for choosing a breed
- [Dog care basics]({u}care.html): feeding, healthy weight, exercise, tooth brushing, grooming, UK microchip law and heatstroke first aid
- [Dog health basics]({u}health.html): normal temperature, heart and breathing rates, core vaccines and booster intervals, emergency warning signs, poisoning
- [Dog training]({u}training.html): why vets recommend reward based training, how markers, luring and shaping work, first skills, tools to avoid
- [Dog behavior]({u}behavior.html): stress signals, puppy socialization, the dominance myth and a general approach to problem behavior
- [Dog FAQ]({u}faq.html): short sourced answers to common dog questions
- [Dog glossary]({u}glossary.html): plain English definitions of dog care, health and training terms

## Games
- [Dog games hub]({u}games/): three free original games, no sign up
- [Snack or Nope?]({u}games/snack-or-nope/): sort people foods into Safe, Caution or Toxic for dogs, with sources
- [Wag Signals]({u}games/wag-signals/): dog body language quiz based on RSPCA and ASPCApro guidance
- [Fetch Spotter]({u}games/fetch-spotter/): fetch timing game teaching which ball colors dogs see best (AKC)

## Blog
- [Why do dogs circle before lying down? What studies show]({u}blog/why-do-dogs-circle-before-lying-down.html)
- [Do dogs prefer praise or food? Most work harder for treats]({u}blog/do-dogs-prefer-praise-or-food.html)
- [Do dogs know when you are sad? They respond to crying]({u}blog/do-dogs-know-when-you-are-sad.html)
- [Why do dogs make puppy dog eyes? A muscle wolves mostly lack]({u}blog/why-do-dogs-make-puppy-dog-eyes.html)
- [Do dogs like baby talk? Puppies do, and adult dogs like it with dog words]({u}blog/do-dogs-like-baby-talk.html)
- [Can dogs learn the names of their toys? A few gifted dogs can, fast]({u}blog/can-dogs-learn-toy-names.html)
- [Can dogs sense heat with their nose? A 2020 study says yes]({u}blog/can-dogs-sense-heat-with-their-nose.html)
- [Do dogs recognize themselves in a mirror? Not by sight, but maybe by smell]({u}blog/do-dogs-recognize-themselves-in-mirror.html)
- [Why do dogs wag their tails? It signals arousal, not just happiness]({u}blog/why-do-dogs-wag-their-tails.html)
- [Why does my dog stare at me?]({u}blog/why-does-my-dog-stare-at-me.html): a stare can be a request, affectionate gaze, or a hard-stare warning; blank staring can need a vet (AKC, National Geographic on Nagasawa 2015, ASPCA, VCA)
- [Dog separation anxiety: what helps?]({u}blog/dog-separation-anxiety-what-helps.html): signs, ruling out medical causes, gradual training and when to get professional help (ASPCA)
- [Why do dogs' eyes glow in the dark? The tapetum explained]({u}blog/why-do-dogs-eyes-glow-in-the-dark.html): the tapetum lucidum reflects light behind the retina, causing eyeshine; colors vary; dogs without a tapetum show red eye; see a vet if the glow changes. (VCA, ACVO, South Texas Veterinary Ophthalmology, UW Madison)
- [Why do dogs get the zoomies? FRAPs explained]({u}blog/why-do-dogs-get-the-zoomies.html): normal bursts of running that release pent up energy or stress; common triggers and safe footing (Cornell CVM, PetMD)
- [How do dogs drink water? A fast tongue pulls up a column of water]({u}blog/how-do-dogs-drink-water.html)
- [Do dogs understand pointing? Yes, and puppies can do it from about 8 weeks]({u}blog/do-dogs-understand-pointing.html)
- [Can dogs smell fear? The evidence says they can pick up on it]({u}blog/can-dogs-smell-fear.html)
- [Why do dogs yawn? Sometimes stress, sometimes they catch yours]({u}blog/why-do-dogs-yawn.html)
- [Do dogs feel jealousy? They show jealousy-like behaviour in experiments]({u}blog/do-dogs-feel-jealousy.html)
- [Do dogs dream? They have REM sleep, but dreams are still unproven]({u}blog/do-dogs-dream.html)
- [Why do dogs tilt their heads? It may mean they are listening hard]({u}blog/why-do-dogs-tilt-their-heads.html)
- [Why do dogs eat grass? Usually because it is normal]({u}blog/why-do-dogs-eat-grass.html)
- [Can dogs see color? Yes, mostly blues and yellows]({u}blog/can-dogs-see-color.html)
- [My dog ate chocolate: how much is dangerous?]({u}blog/dog-ate-chocolate.html)
- [The puppy socialization window: when it closes and what to do]({u}blog/puppy-socialization-window.html)
- [How often do dogs need vaccines? Core and non core vaccines explained]({u}blog/dog-vaccine-schedule.html)
- [Is the "alpha dog" idea true? What the research says about dominance]({u}blog/alpha-dog-myth.html)
- [Is my dog overweight? How to use the 9 point body condition score]({u}blog/is-my-dog-overweight.html)

## Optional
- [About]({u}about.html): who operates the site and how content is researched and sourced
- [Editorial and sourcing policy]({u}editorial/): which documents count as sources, how a claim is checked, how images are labelled, and how to ask for a correction
- [Contact]({u}contact.html): email joshuaofisrael@gmail.com or use the contact form
- [Privacy]({u}privacy.html): data controller and ownership details; hosting logs, Google Fonts and the FormSubmit contact form only
- [Terms of use]({u}terms.html): owner and contracting party; general information only; Florida law
- [Photo credits]({u}credits/): source, author and licence for every photo (Wikimedia Commons, CC BY, CC BY-SA, public domain)
- [Image policy]({u}image-policy/): AI generated images are labelled as such; licensed real photographs are credited on the photo credits page
- [Disclaimer]({u}disclaimer.html): not veterinary advice, emergency contacts, advertising and affiliate disclosure
"""
