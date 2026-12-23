# M21 — Scene Graph, VideoEditProgram & Rendering Architecture

**Layer:** 05 — Execution  
**Status:** Planned; source reconciliation required  
**Implementation:** Not implemented

## Source-derived responsibility catalogue

- **Scene Execution Graph** — Translate compiled scene decisions into typed execution nodes.
- **Composition Execution** — Apply Visual Syntax, feature contracts, bounding boxes and spatial transformations.
- **VideoEditProgram Contract** — Define the renderer-ready instructions and their provenance.
- **OpenTimelineIO Architecture** — Represent tracks, clips, timing, transitions, gaps, audio and media references.
- **Frame-Level Execution** — Calculate transforms, keyframes, motion, animation and easing.
- **Media Processing &amp; Rendering** — Integrate FFmpeg, Remotion, ConsciousCuts and applicable image-processing libraries.
- **Authentic Media Preservation** — Enforce the applicable V2 zero-AI-visual-generation doctrine and source-media restrictions.
- **Scoped Regeneration &amp; Recovery** — Repair affected scene nodes or composition regions without independently regenerating the entire production.

## Required next work

1. Crosswalk this revised catalogue against original and intermediate 22-module versions.
2. Assign source specifications, standards, solutions and legacy assets.
3. Define module-owned contracts and consumers; avoid duplicate shared infrastructure.
4. Identify inputs, outputs, preconditions, postconditions, dependencies and measurements.
5. Define executable acceptance tests and integration proof.
