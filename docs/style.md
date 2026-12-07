# Visual style: Comic-Noir (channel signature)

One look across every video. If a frame doesn't scream this style, it doesn't ship.

## Core recipe
- **Medium:** graphic-novel / ink illustration, heavy brush inks, visible paper grain or halftone dots
- **Palette:** near-black ink (#0e1420), desaturated teal-steel blues, bone/off-white highlights (#e8e3d3), ONE hot accent — blood red (#c0392b) or amber (#d4a017), never both in the same frame
- **Light:** hard single-source light, deep shadow, rim light on subjects. No soft studio lighting, ever
- **Composition:** one subject, one focal plane, generous dead space for the zoom/pan. Faces (if any) in extreme close-up, eyes doing the work
- **Texture:** slight film grain / print misregistration is good; clean CGI smoothness is bad

## Prompt suffix (append to every scene prompt)

    , graphic novel ink illustration, heavy black inks, dramatic chiaroscuro,
    limited palette of deep teal, bone white and a single red accent,
    halftone print texture, gritty paper grain, cinematic 9:16 composition, no text, no letters, no watermark

## Negative prompt

    photorealistic, 3d render, cgi, plastic skin, anime, pastel colors, rainbow,
    soft lighting, studio lighting, text, watermark, signature, busy background, crowd scene

## Per-scene prompt template

    [SUBJECT doing one legible thing] + [one strong environment] + [time-of-day/weather for mood] + [style suffix]

Keep each scene to ONE beat. If the prompt needs two actions, split it into two scenes.
Cast a consistent "narrator" character (same face, same coat) when scenes need a human anchor.

## Rules
1. Subject legible at 150px thumbnail size — if you can't name the subject at a glance, simplify.
2. Red accent appears in ≤1 element per scene.
3. No text inside the artwork (MPT burns captions; baked-in text fights it).
4. Same seed family / same artist-style keywords across the whole video.
5. Every image must work as a paused frame: one clear subject, readable silhouette.

## Demo scene set (ocean salt, v2)
1. Weathered hand holding a single salt crystal over a black sea — "the hook"
2. Acid rain eating through mountain rock, red minerals bleeding out
3. Aerial river delta smuggling minerals to the sea, storm light
4. Open ocean horizon under a torn black sky, one tiny gull
5. Underwater strata cross-section, ancient seabed glowing faintly in the dark
