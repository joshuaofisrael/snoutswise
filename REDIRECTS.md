# Redirects (lookup rebrand)

Cloudflare Pages serves `_redirects` as HTTP 301 when this branch is deployed.
Ranking evergreen blog URLs are **not** redirected.

| From | To | Status | Reason |
| --- | --- | --- | --- |
| `/blog/big-dogs-age-faster-dna-study.html` | `/dog-age-calculator.html` | 301 | Thin news post; aging lookup lives on the dog-years / age calculator pages |
| `/blog/big-dogs-age-faster-dna-study` | `/dog-age-calculator.html` | 301 | Extensionless twin |
| `/blog/dogs-bouba-kiki-effect-study.html` | `/behavior.html` | 301 | Thin news post; behavior hub covers communication research |
| `/blog/dogs-bouba-kiki-effect-study` | `/behavior.html` | 301 | Extensionless twin |
| `/blog/dog-dementia-brain-study.html` | `/health.html` | 301 | Thin news post; health hub covers senior dog care |
| `/blog/dog-dementia-brain-study` | `/health.html` | 301 | Extensionless twin |

## Ranking URLs kept in place

Examples with Search Console clicks or strong impressions that stay at their paths:

- `/breeds.html`
- `/can-dogs-eat.html`
- `/dog-age-calculator.html`
- `/blog/why-do-dogs-eyes-glow-in-the-dark.html`
- `/blog/do-dogs-understand-pointing.html`
- `/blog/do-dogs-recognize-themselves-in-mirror.html`
- `/blog/why-do-dogs-make-puppy-dog-eyes.html`
- Other evergreen why/do posts and tools
