# NanoBanana MCP -- Thumbnail Image Generation

Optional image generation for the `thumbnail` sub-skill. Load this file only when the
NanoBanana MCP server is configured; otherwise deliver text briefs (see
`references/integrations/fallbacks.md`).

## Tool

`generate_image`

## Recommended thumbnail settings

| Setting | Value | Why |
|---------|-------|-----|
| `aspect_ratio` | `"16:9"` | YouTube standard |
| `resolution` | `"4k"` | Maximum quality for the 1280x720 YouTube requirement |
| `model_tier` | `"nb2"` | Default -- best balance of speed and quality for production assets |
| `output_path` | user's project directory or `~/nanobanana-images/` | -- |

**Detection:** Attempt a `generate_image` tool call. If unavailable, deliver text-based
thumbnail briefs only -- they are detailed enough for any designer to execute.

## Workflow

1. After generating the primary thumbnail brief, convert it into a detailed image generation prompt
2. Generate the primary thumbnail: call `generate_image` with a prompt derived from the brief
   (focal point, expression, text overlay, colour palette, composition all specified)
3. Generate each A/B variant: call `generate_image` with the variant's modified prompt
4. Present all 4 images (primary + 3 variants) to the user for review
5. If the user requests refinements, use iterative prompting to adjust

**Cost:** primary thumbnail + 3 A/B variants = 4 `generate_image` calls per brief.

## Prompt engineering tips for thumbnails

- Specify "YouTube thumbnail style" in the prompt
- Include text rendering instructions: `text "[WORD]" in bold white sans-serif with black stroke`
- Specify face expressions precisely: "genuine shocked expression with wide eyes and open mouth"
- Include background colour: "solid [colour] background" or "blurred [scene] background"
- Add "high contrast, vibrant colours, clean composition" for thumbnail aesthetics
- Mention "legible at small size" to encourage clear focal points

## Fallback

If NanoBanana MCP is unavailable, deliver the text-based thumbnail brief only. The brief is
detailed enough for any designer to execute.
