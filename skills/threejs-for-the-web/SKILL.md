---
name: threejs-for-the-web
description: "Build general-purpose Three.js experiences beyond games: website heroes, product viewers and configurators, data visualization, maps and globes, education simulations, dashboards and interactive storytelling. Covers scene architecture, glTF asset pipeline, lighting and materials, custom shaders, React Three Fiber and Next.js integration, performance budgets, mobile fallbacks and accessibility. Use when adding, debugging or optimizing Three.js/WebGL in any web product."
category: development
---

# Three.js for the Web (Not Only Games)

Three.js is a scene-graph library over WebGL (with a WebGPU path maturing).
Games are one use; the larger market is ordinary web products: a product
viewer that sells, a globe that explains, a simulation that teaches, a hero
scene that makes a landing page memorable. This skill is for those.

## Decide first: is 3D earning its place?

Use Three.js when the user must **rotate, explore, configure, or understand
space** — a shoe in every colour, a building floor by floor, air routes over
a globe, molecules you can pull apart. Do not use it for decoration that a
CSS gradient, SVG, or short video does cheaper: every 3D scene costs bundle
size, battery, and a fallback story. State the job of the scene in one
sentence before writing code; if you cannot, skip 3D.

## Use-case map

| Job | Typical build | Watch out for |
|---|---|---|
| Website hero | One focal object, slow idle motion, scroll or pointer parallax | Never block first paint; poster image first, canvas fades in |
| Product viewer / configurator | glTF model, OrbitControls with limits, material/colour/part swaps, annotations | Real dimensions and colours; loading progress; AR handoff where supported |
| Data visualization | Instanced bars/points/arcs, custom shaders for gradients, HTML labels projected from 3D | A 2D chart is clearer for exact values — 3D must add spatial meaning |
| Maps & globes | Sphere + texture or vector tiles, pins/arcs as instanced geometry, lat/lng → xyz conversion | Label collision, zoom limits, tile licensing, no invented coordinates |
| Education / simulation | Parameter sliders driving a model (orbit, pendulum, anatomy layers), step-by-step states | Correctness over beauty; label everything; pause and reset controls |
| Dashboard / digital twin | Live data bound to object colour/position, raycast picking, detail panel in HTML | Update data without rebuilding geometry; throttle re-renders |
| Storytelling / scrollytelling | Scroll progress mapped to camera path and scene states | Smooth the scroll value (lerp); respect reduced-motion |
| Games | Fixed-timestep loop, physics, input, audio | See dedicated game skills; the rules below still apply |

## Architecture that stays maintainable

- **Separate scene code from UI code.** A plain module owns renderer, scene,
  camera, and the render loop; the framework (React/Vue/vanilla) owns
  buttons, panels, and state, and talks to the scene through a small API
  (`setColor()`, `focusPart(id)`, `dispose()`).
- **One render loop, delta-time based.** Use `requestAnimationFrame` with a
  clamped delta (`Math.min(delta, 0.05)`) so tab-switches do not teleport
  animations. For simulations, accumulate fixed steps inside the frame.
- **Render on demand when static.** Product viewers and heroes often only
  need a frame when something changes (controls damping, animation, data).
  A `needsRender` flag saves battery and laptop fans.
- **Dispose properly.** On unmount: cancel the loop, remove listeners,
  traverse and dispose geometries, materials, and textures, and call
  `renderer.dispose()`. SPA route changes leak GPU memory otherwise.
- **Resize via ResizeObserver** on the container, update camera aspect and
  renderer size, and cap pixel ratio: `Math.min(devicePixelRatio, 2)` —
  and 1.5 or lower on large canvases / weak GPUs.

## Assets: the pipeline is the product

- Prefer **glTF binary (.glb)**. Compress geometry (Draco or meshopt) and
  textures (KTX2/Basis); keep a hero model in low single-digit megabytes.
- Set texture colour space correctly (`SRGBColorSpace` for colour maps,
  linear for roughness/normal/data maps) — wrong colour space is the most
  common "washed out model" bug.
- Bake what does not move: ambient occlusion and static shadows into
  textures or lightmaps instead of paying for real-time shadow maps.
- Load with a manager and show honest progress; preload only what the first
  view needs, lazy-load the rest. Cache shared models — never re-download
  per instance.
- Verify scale and origin in the source tool (metres, Y-up) before export;
  fix units in the asset, not with magic scale factors in code.
- Check every asset's licence and keep attribution with the project.

## Lighting and materials

- Start from an environment map (image-based lighting) plus one directional
  light; that combination makes PBR materials (`MeshStandardMaterial` /
  `MeshPhysicalMaterial`) look right with little code.
- Fewer unique materials = fewer shader programs = faster. Share materials;
  vary colour via vertex colours or instance colour where possible.
- Tone mapping (`ACESFilmicToneMapping`) and correct output colour space
  matter more than extra lights. Tune exposure before adding lights.
- Shadows: one shadow-casting light, tight shadow camera bounds, modest map
  size. On mobile, consider baked or blob shadows instead.

## Shaders without tears

- Reach for built-in materials first; write a `ShaderMaterial` or
  `onBeforeCompile` patch only for effects they cannot express (gradient
  arcs, fresnel glow, data-driven colour ramps, dissolve, point clouds).
- Keep uniforms as the API between JS and GLSL; animate via a time uniform,
  not by recompiling.
- Data viz pattern: pass per-instance values as instanced attributes and
  colour in the shader — one draw call for thousands of data points.
- Test shader changes on a weak GPU profile; fragment cost scales with
  pixels covered, so full-screen effects are the expensive ones.

## React / Next.js integration

- React Three Fiber (R3F) + drei is the standard React route; keep the
  canvas in a client component and dynamically import it (`ssr: false`) —
  WebGL needs `window`.
- Do not put per-frame values in React state. Mutate refs inside
  `useFrame`; use state only for UI-level changes (selected part, colour).
- In Next.js, code-split the 3D route/component so pages without 3D never
  download three.js. Check the bundle: three is large, tree-shake imports
  and import addons from `three/addons/...` paths.
- MapLibre/Mapbox-style maps and Three.js can share a scene (custom layers),
  but a textured globe with instanced pins is simpler and licence-light for
  most "places" storytelling. Never load map tiles from a CDN your host or
  licence does not allow.

## Performance budget (set numbers before building)

- Draw calls: aim under ~100 for mobile scenes, a few hundred on desktop.
  Merge static geometry; use `InstancedMesh` for repeats (pins, bars,
  particles, trees).
- Triangles: budget per device tier; use LOD or simpler geometry on mobile.
- Textures: 1024px is plenty for most web use; 2048 for a hero close-up.
  KTX2 keeps GPU memory down versus PNG/JPEG uploads.
- Measure, do not guess: `renderer.info` (draw calls, triangles), frame
  time in devtools, and a mid-range Android phone as the reference device.
- Degrade gracefully: detect weak GPUs / `prefers-reduced-motion` /
  data-saver and offer a static image or reduced scene. A blank canvas is
  a bug; a poster fallback is a feature.

## Interaction and accessibility

- Raycasting for picking; enlarge hit areas with invisible proxy meshes.
- Constrain OrbitControls (min/max distance, polar angle, pan limits) so
  users cannot get lost inside the model. Enable damping, disable controls
  while page scroll should win on touch devices.
- Canvas is invisible to screen readers: provide the same information as
  HTML — captions, data tables, part lists, keyboard-operable controls.
  Every action available by dragging must exist as a button or input.
- Respect `prefers-reduced-motion`: stop idle rotation and camera flights.
- Labels: HTML overlays projected each frame beat sprites for crisp text;
  hide labels that face away or collide.

## Debugging checklist

1. Black scene → check colour space/tone mapping, light intensity, camera
   near/far and position, model scale (a 0.001-unit model looks empty).
2. Washed out / too dark → environment map missing, wrong texture colour
   space, exposure.
3. Jitter → unsmoothed scroll/pointer values, delta-time not clamped,
   controls fighting a camera animation.
4. Slow → count draw calls and pixel ratio first, then shadow maps, then
   transparent overdraw, then shader cost.
5. Memory grows on navigation → missing dispose on unmount.
6. Works on desktop, blank on phone → texture size limits, WebGL context
   loss, uncompressed huge assets; add context-loss handling and fallback.

## Workflow

1. Write the one-sentence job and the device/performance budget.
2. Prototype with primitives and real data shapes before real assets.
3. Build the asset pipeline (compress, colour space, scale) once, scripted.
4. Scene module + small API; UI in the framework; HTML fallback content.
5. Profile on a real mid-range phone; cut draw calls/textures until smooth.
6. Accessibility pass: keyboard path, reduced motion, text alternative.
7. Ship behind lazy loading so non-3D pages stay fast.

## Honesty rules

- Do not invent coordinates, dimensions, or data points for maps and
  visualizations; plot only verified data and say what is approximate.
- Do not claim AR, physics, or photorealism the build does not have.
- Keep asset licences and attributions visible where required.
