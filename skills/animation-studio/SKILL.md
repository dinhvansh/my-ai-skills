---
name: animation-studio
description: Analyze reference videos, plan original vertical animated shorts, stage Three.js scenes with Remotion, and review the rendered result. Use for video breakdowns, storyboards and 2D characters in 3D worlds.
---

# Animation Studio

Use only the stages needed for the request. For installation see README.md. Keep project files outside the skill directories.

1. Inventory inputs, target aspect ratio, duration, language, voice track, and render budget. Default to 9:16 at 30 fps for a new short. Keep private footage local unless the user approves external processing.
2. Use watch for timestamped frames and transcript, rea-video for shot breakdowns and shot-director for lens, staging and camera motion. Record evidence in references/STYLE_BLUEPRINT.md with time ranges, visible action, cuts, palette, dialogue and uncertainties. Distinguish samples from exhaustive analysis. For every-frame requests decode in presentation order, retain timestamps, compare the decoded count with the inspected count and disclose gaps. Stop here for analysis-only requests.
3. Write an original script with a short opening hook, escalation and payoff. Time to the supplied narration if available. Plan shots.json with id, startFrame, endFrameExclusive, narration, action, camera and sound cues. Require contiguous intervals starting at 0 and a final boundary matching the composition duration.
4. Follow cartoon-3d-short for the project layout. Map the shot plan to the template's story.ts explicitly. Select threejs-fundamentals, threejs-animation and other threejs-* skills as needed. Keep character design consistent. Drive animation from the Remotion frame and fps, seed randomness, and preload assets.
5. Use webapp-testing to inspect the local preview and browser errors. Render stills at cuts and motion peaks, then a low-resolution preview. Check clipping, captions, sync and missing frames. Render the requested aspect ratio and verify the output duration, dimensions and audio streams. Report paths, checks actually run and any skipped steps.
