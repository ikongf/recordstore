# Story 19C: Continuous Horizontal Glide & Cover Flow Bin Experience

## User Story
As a music discoverer in the Virtual Record Store, I want to glide/drag smoothly through a large bin of vinyl records with physical momentum and a dynamic center focal point, so that I can easily browse 20–100+ albums in a single bin without being limited by narrow clicking targets.

## Core Interaction Mechanics
1. **Continuous Horizontal Drag / Momentum Physics:**
   - Input: mouse drag, horizontal trackpad scroll/swipe, touch flick.
   - Smooth continuous motion with inertia and friction deceleration (no rigid snaps or pagination buttons).
2. **Dynamic Center Focal Point:**
   - Center sleeve rotates face-forward (`rotateY(0deg)`), elevates slightly in Z-depth, and exposes full artwork clarity.
   - Left/right sleeves angle outward (`45°..60°`) into receding stacks.
   - High capacity: supports 20–100+ LPs per bin with wrap-around looping or genre/alphabetical divider tabs.
3. **Seamless Large 12" LP Inspection Mode:**
   - Clicking the center record pulls it forward into the large 12" LP stage.
   - Clicking again flips the record in 3D to inspect the back cover.
   - Returning drops it back into its exact gliding position.
4. **Optional Subtle Web Audio Tactile Sound FX:**
   - Cardboard glide swish when scrolling.
   - Sleeve lift and drop click.
   - Faint vinyl surface static / needle drop on playback.