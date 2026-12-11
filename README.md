# Lithuanian language skill

<img src="assets/weave.svg" width="100%" alt="Loose threads coming together into the diamond pattern of a Lithuanian woven sash">

Write, translate and review Lithuanian in Codex or Claude Code. The skill has five workflows for documents, chat, social posts, localization and language audits. Each opens on demand. A shared grammar guide and source guide support decisions about inflection, audience and terminology.

**[Browse the HTML dashboard](index.html)** · **[Read the wiki on GitHub](wiki/index.md)** · **[Open the skill](skills/lithuanian/SKILL.md)**

Open `index.html` in a browser after cloning or downloading the file. The dashboard includes the workflow text, research articles and source notes in one file and works offline. On GitHub, the wiki link opens the rendered Markdown.

## Install from GitHub

Both marketplaces install the same skill and its references. Access to the repository is required.

**Codex**

```sh
codex plugin marketplace add Darth-Carrotpie/language-skill-LT
codex plugin add lithuanian@lithuanian-language
```

**Claude Code**

```sh
claude plugin marketplace add Darth-Carrotpie/language-skill-LT
claude plugin install lithuanian@lithuanian-language
```

Start a new chat after installation. To test a local checkout, substitute its absolute directory for the GitHub repository in the marketplace-add command. The marketplace name for installation stays the same. [Codex packaging guide](https://developers.openai.com/plugins/build/plugins) · [Claude marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace)

## Try it

| Task | Prompt |
|---|---|
| Document | Parašyk dalykinį laišką Rasai. Paprašyk iki penktadienio peržiūrėti sutarties projektą. |
| Chat | Draugas klausia „Ar prisijungsi vakare?“ Atsakyk trumpai, kad galėsi po aštuonių. |
| Social | Parašyk bibliotekos įrašą apie šeštadienio knygų mainus. Kreipkis į skaitytojus daugiskaita. |
| Localize | Translate “You received {count} messages” into Lithuanian. Show the forms for 1, 2, 11 and 21. |
| Audit | Patikrink „Ačiū Rasa už pagalbą“. Paaiškink taisymą ir nurodyk skyrybos taisyklę. |

## Research and maintenance

<img src="assets/sodas.svg" width="240" align="right" alt="A sodas, the Lithuanian straw mobile, drawn as linked octahedra around an amber core">

The [research index](wiki/research/index.md) maps questions to articles. Each article links to collected excerpts and provenance in [raw/lithuanian](raw/lithuanian). Lithuanian sample sentences are editorial examples unless identified as source material. For a live audit, look up the exact term, construction, or dated usage in the linked source.

Edit workflows in [the plugin](skills/lithuanian) and research in [the wiki](wiki/index.md). Rebuild the offline dashboard with `uv run scripts/build_dashboard.py`. The plugin and the generated HTML have no runtime dependencies.
