# Thunder Boy bilingual recreation workflow

Chapter 1 is complete. Leave all its files unchanged. Start with Chapter 2 and repeat this workflow for every remaining chapter in order, in English and Hindi. Read the original before making pages. Use Chapter 1 for style and the last completed chapter for continuity. Resolve accidental visual differences using the saved reference sheets.

## 1. Read the source in comics-admin

1. Open comics-admin in read-only mode. Find Thunder Boy and confirm the series, chapter number, title and edition. If multiple records match, resolve the ambiguity before selecting one.
2. Read the entire chapter in both languages in the reader's order, including covers, credits, captions, signs, sound effects and closing pages. Check the previous chapter's ending for continuity.
3. Record the source IDs, revision or retrieval date, and page order in working notes. Pair the two editions by scene and panel. Flag missing pages, different cuts or conflicting speakers before drawing.
4. If access is unavailable, request an export or readable page images of both editions. Continue local reference checks. Leave source fidelity unverified until the original is available. Never invent missing dialogue or silently translate a missing edition.

## 2. Map each page before generating art

Keep one row per text element in working notes. Include silent panels with an empty text field.

| Source page / panel | Output page / panel | Shot, action and continuity | Speaker, text type and reading order | Exact English | Exact Hindi |
| --- | --- | --- | --- | --- | --- |

Preserve panel boundaries, camera angles, expressions, gestures, timing, reveals and page turns. Track the position of characters, props, clothing, injuries and light sources between panels. Match each line to its speaker and balloon. Compare the complete map to both originals before starting production.

## 3. Reuse the original reference sheets

Open the relevant sheets below before planning new artwork. These nine originals define the recurring cast and locations.

- [Arya Sharma](character%20reference/Arya%20Sharma.png)
- [Grey Tabby Cat Pose Sheet](character%20reference/Grey%20Tabby%20Cat%20Pose%20Sheet.png)
- [Ishita Sharma](character%20reference/Ishita%20Sharma.png)
- [Maa’s Warm Character Reference Sheet](character%20reference/Maa%E2%80%99s%20Warm%20Character%20Reference%20Sheet.png)
- [Papa Character Sheet_ Expressions and Poses](character%20reference/Papa%20Character%20Sheet_%20Expressions%20and%20Poses.png)
- [Comic Rooftop Nightscape_ City Views](place%20reference/Comic%20Rooftop%20Nightscape_%20City%20Views.png)
- [Cozy Indian Apartment Interior](place%20reference/Cozy%20Indian%20Apartment%20Interior.png)
- [Futuristic Biotech Laboratory Interior](place%20reference/Futuristic%20Biotech%20Laboratory%20Interior.png)
- [Ishita’s Cozy Bedroom Workspace Design Sheet](place%20reference/Ishita%E2%80%99s%20Cozy%20Bedroom%20Workspace%20Design%20Sheet.png)

Check for newer sheets too. If existing images cover the chapter, skip steps 2 and 3. A new chapter, camera angle or lighting change alone does not require another sheet.

1. Inventory the chapter’s characters, outfits, recurring props, locations and power effects. Match each to an existing sheet in GitHub. Reuse matching designs across chapters. Preserve intentional story changes and record when they first appear.
2. Only create a sheet for a new recurring design or lasting change required by the source. Record the gap first. For a character include front, profile, back, expressions, outfit colors and accessory placement. For a location include a wide view, reverse view, entrances, landmarks and lighting. For props and powers show scale, distinctive details and each relevant state. Use the nearest existing sheets as image inputs.
3. Check the views against one another and the last completed scene. Correct inconsistent proportions, mirrored accessories or impossible layouts before use. Save new PNGs with descriptive versioned names in `character reference/`, `place reference/` or `prop reference/`. Keep older versions.
4. In each chapter’s `continuity.md`, list the exact reference paths, scene and page ranges, starting state, intentional changes and ending state. Record unresolved conflicts separately. Commit the sheets and notes to GitHub and verify the remote commit contains them before producing pages. If saving fails, retain local work and report the blocker.
5. Attach the relevant saved images to every generation. For Arya, use [the original sheet](character%20reference/Arya%20Sharma.png) for anatomy, watch on his left wrist and bracelets on his right. Optionally consult [the supplemental lighting study](character%20reference/Arya%20Sharma%20lighting%20v1.png) for color only. The original Arya sheet takes precedence. Follow the scene notes for backpack presence and power activation.

## 4. Create one shared art master

- Inspect the relevant sheets in `character reference/` and `place reference/`. Match Arya, Ishita, Maa, Papa and the grey tabby to their sheets when present. Check the rooftop skyline, apartment, bedroom and laboratory against the corresponding location sheets.
- Review Chapter 1 at full resolution. Use page 0 for cover composition, page 1 for rooftop lighting and close-ups, page 7 for action cuts and page 13 for lightning and layered voices. Follow the source scene for the actual composition.
- Work in numeric order. Supply the source page, relevant sheets and preceding approved page as visual references. Reserve room for the longer of the two text versions. Keep lettering, balloons and effects that vary by language on separate editable layers.
- Compare the result side by side with the source panel by panel. Correct local errors while preserving approved areas. Reuse existing approved art when it matches. Save the clean master in `Raw/` before lettering either edition.

## 5. Letter both editions

Start both exports from the same master. Preserve faces, outlines, colors, framing and panel geometry. Typeset the exact source wording with editable text. Retain punctuation, pauses, emphasis, names, jokes, credits and sound effects. Match balloon shape, tail direction, speaker order and narrative voice.

- **English** — follow the English source, including capitalization and contractions.
- **Hindi** — Chapter 1 uses Romanized Hindi, as seen on page 1. Preserve the source script, spelling, code-switching and forms of address. If the source uses Devanagari where the remake uses Romanized Hindi, confirm the intended script before converting it.
- Adjust wrapping and balloon padding separately for each edition. Keep text readable at phone size and clear of faces, gutters and trim. Never shorten dialogue just to fit.

## 6. Export and verify

Use the existing case-sensitive layout. Chapter 1 contains 1024 × 1536 portrait PNGs numbered 0 through 13 in each folder. Page 0 is the cover. Derive later chapter lengths from the source.

```text
chapter 2/Raw/0.png
chapter 2/english/0.png
chapter 2/hindi/0.png
```

For subsequent chapters use `chapter N/` with the same three subfolders. Use unpadded numeric filenames and review in numeric order. Stage revisions separately and preserve existing originals until replacement is authorized.

- [ ] Compare consecutive panels and the previous chapter’s ending with the saved sheets. Fix unexplained changes in the master and re-export both editions. Update the ending state for the next chapter.
- [ ] All three folders have the same expected page numbers. Every PNG opens at the intended dimensions.
- [ ] Each panel matches the source action, cast, setting, framing and reading order. Check continuity across page turns.
- [ ] Overlay the two editions against the master. Investigate changes outside lettering and balloon areas.
- [ ] Proofread each edition against its own source at full size. Check every line, speaker, caption, effect, title and credit. Review both editions again at phone size.
- [ ] Report page counts, checks performed, discrepancies and outstanding decisions. Mark a chapter source-verified only after comparing every page in both languages. Keep comics-admin unchanged unless the user explicitly requests an upload or publication.
