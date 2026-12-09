# Counts and Lithuanian interface strings

> Sources: Unicode CLDR · Language plural rules, Lithuanian; Laimutė Bučienė · Lietuvių kalbos sintaksė, p. 38
> Raw: [plural](../../raw/lithuanian/plural.md); [government](../../raw/lithuanian/government.md)
> Updated: 2026-12-09

Test grammatical case as well as CLDR plural selection.

Design the whole message before translating a noun. For a standalone count of letters, use *1 laiškas*, *2 laiškai*, *10 laiškų*, *11 laiškų*, *21 laiškas*, *22 laiškai*. For fractional quantities choose a countable measure: *1,5 litro*. In Lithuanian CLDR cardinal rules a nonzero fractional part selects “many”, while the integer teens select “other”. The category names are software labels.

The verb can still require another case: *Gavote 1 laišką*, *Gavote 2 laiškus*, *Gavote 11 laiškų*. A fragment that works as a badge can fail inside a sentence. If a placeholder contains a person’s uninflected display name, use a separate name label or a grammatical construction that allows the exact value. Keep placeholder spelling and plural-selector syntax intact. Test zero, teens, numbers ending in one and two, and decimals when supported.

## See also

[A reproducible language audit](../research/audit.md)
