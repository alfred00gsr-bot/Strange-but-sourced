# Daily playbook
Goal each day: 3 new Shorts, scheduled public on YouTube at 10:00, 14:00 and 16:00 America/Chicago.

1. Read `posted.json`. Never repeat a story in it. Pick three from Backlog below, or find new ones. Vary the subject within a day.
2. Fact-check first. Each story needs at least two solid, independent sources that were opened and read. If sources disagree, say so or use the cautious wording. If the famous version is a myth, make the correction the twist. Drop any story that cannot be confirmed.
3. Write 11 to 15 short spoken lines, 30 to 42 seconds. Line 1 is a surprising hook. Include one twist and a dry last line. Spell numbers out in the spoken version. Respell hard names.
4. Draw with `kit/sbs.py`. Copy the structure of `stories/11_war_of_the_bucket.py` or `12_ketchup_medicine.py` (the `Story` class). Each story gets its own scenes, props and characters: 7 to 9 scenes. Add new reusable props to the kit. Do not reuse whole scenes from an earlier story.
5. Setup: pip install --break-system-packages kokoro-onnx soundfile cairocffi numpy; download kokoro-v1.0.onnx and voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ and set KOKORO to that folder. Fonts: Anton and Inter.
6. Run the story without `full`, look at the key-frame sheet, fix overlaps, hidden text and wrong dates, then render once with `full`. Check length, 1080x1920 and loudness near -16 LUFS.
7. Commit story, video and `posted.json`, push to main, and confirm the raw video link returns 200.
8. Schedule in Metricool with the settings below, then read the schedule back.

Layout: headline centre y 270 to 430, action y 500 to 1220, caption y 1455, sources y 1565. Keep everything important above y 1600.
Avoid: gore, sexual content, drug use, self-harm, living private people, current politics. These risk an age restriction.

YouTube settings: type short, privacy public, category EDUCATION, madeForKids false, isAiGeneratedContent false (clearly animated; the description says the voice is AI), autoPublish true.
Description: one or two sentences, then "Original animation, AI voiceover.", then "Sources:" with the links, then three hashtags ending in #shorts.

## Backlog (not fact-checked)
Dancing plague of Strasbourg 1518; Great Molasses Flood 1919; Berners Street hoax 1810; Tulip mania myth; The Great Stink 1858; Emperor Norton of San Francisco; The man who sold the Eiffel Tower; Boston's 1897 subway fears; London beer flood 1814; Balloon riot 1864; The Cadaver Synod 897 (keep it mild); Potato statue trick of Parmentier; Pigeon-guided missile project; The Pig War 1859; Moon hoax of 1835; Mechanical Turk 1770; The lost Lunokhod 1 reflector found in 2010; Toilet that sank a U-boat, U-1206; Napoleon attacked by rabbits (check for myth); Cobra effect (check for myth)
