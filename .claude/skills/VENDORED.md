# Vendored and reviewed animation skills

Sangam asked (2026-12-14) to install the skills from 15 public repos and use them to improve
fight animation and direction. Each repo was cloned and its SKILL.md read. The scripts of the two
installed skills were scanned for network and shell use. Their only network calls are opt-in
API helpers (ElevenLabs and OpenAI TTS, yt-dlp audio fetch), and they run only when a script is
invoked by hand. Every repo below is MIT licensed, except video-studio-kit, which ships no
license file. Each installed skill keeps its LICENSE file.

## Installed here (copied verbatim)

| Skill folder | Source (commit) | Why |
|---|---|---|
| `stick-figure-film/` | lauroguedes/stick-figure-film-skill @ fe5fc73 | Code-drawn stick-figure *fight films*: story bible, escalation rules, camera grammar (push-ins, roll, whip pans, bullet time), impact-frame budget, review checklist. Its Node engine is a reference only. Our renderer stays `fights/` (Python/skia). |
| `opus-js-animations/` | klsoen/opus-js-animations @ be8d579 | Director workflow: brief → treatment → beat table timed to the audio → frame-exact build and review. Useful for planning a fight around the song. |

The repo's own `fight-story-direction` skill turns the lessons from both, plus the v1
Ninja vs Viking critique, into rules for this pipeline.

## Reviewed and not installed

| Repo | Reason |
|---|---|
| kaomei/stickman-video-director | Explainer/whiteboard styles plus video-model prompting; 1.6 GB of assets; no fight content |
| cth9191/animate | Procedural explainers/histories |
| buildwithhanif/claude-animation-skill | Storybook illustration in JS |
| JohnHeibel/ClaudeAnimationBase | JS/WebGL animation base, no skill file |
| Joker-chichi/claude-mv-skill | Painted watercolour music videos |
| deenukhan/story-animator | Narrated kids' stories (Remotion) |
| howseen-ai/claude-motion-design | Product/launch motion graphics |
| artemnovitckii/claude-animation-skills | Explainer reel styles (stick-figure explainer, Kurzgesagt, low-poly…) |
| famfamfam/code-cartoon | HyperFrames code cartoons, fal.ai generation |
| JDhruv14/line-art-animation | SVG line-art UI components |
| kevinbadi/claude-motion-faceless-skills | 74 explainer looks |
| owlinthebarnai/video-studio-kit | GSAP/HyperFrames studio; no license file |
| maverickmaltin/claude-animate-skills | Explainer stick figures, graphs, maps |
