---
name: outprinted
description: "Design parametric 3D-printable CAD parts in Python (build123d), inspect renders, run printability and physics checks, slice with OrcaSlicer, and export STEP/STL/3MF through the local outprinted MCP server. Use when the user asks to design, modify, measure, or check a physical 3D-printable part such as a bracket, hook, holder, enclosure, adapter, jig, replacement part, or mechanism."
category: design
---

# outprinted — Parametric CAD & 3D Printing Workflow

Design editable, parametric 3D-printable parts in Python using [build123d](https://github.com/build123d/build123d) paired with the local [outprinted](https://github.com/outprinted/outprinted) desktop app and MCP server ([outprinted.com](https://outprinted.com)). Everything runs locally on the user's machine with no cloud account required.

## When to use

- The user wants a physical part designed for 3D printing (bracket, hook, mount, enclosure, adapter, jig, organizer, replacement part, or moving mechanism).
- The user brings caliper measurements, a photo, a dimensioned drawing, or an existing STEP/STL/3MF file to rebuild or adapt.
- The user wants to verify whether a model will print cleanly (wall thickness, overhangs, manifoldness, stability, joint clearance) or slice it with OrcaSlicer.

## Core workflow

1. **Read the modeling guide once per session**
   Call `read_guide` before writing geometry so part conventions, slider annotations, and library helpers match the running outprinted version.

2. **Start or resume a part document**
   Call `open_document` (or `list_documents` first when continuing existing work) and share the local viewer link right away so the user can inspect the model live, drag parameter sliders, and point at faces (`pointed`).

3. **Write parametric `main.py` with slider ranges**
   Keep key physical dimensions at the top of `main.py` with slider range comments (`# [min:step:max]`) so the user can fine-tune fit without editing code:

   ```python
   # [Desk edge]
   # Desk thickness measured with calipers (mm)
   desk_thickness = 27.8  # [18:0.2:40]
   wall_thickness = 3.2   # [2.0:0.2:6.0]
   ```

4. **Build and visually inspect**
   Call `build_project` to compile the build123d script and return multi-angle renders plus geometry diagnostics. Inspect the returned images carefully and fix any warnings, unintended intersections, or weak features before moving on. Call `show_document` when a revision is ready for review.

5. **Run pre-print checks**
   Run `check_print` before declaring a part finished to verify manifoldness, minimum wall thickness, overhangs, parameter sweep stability, and slicer estimates. For moving assemblies or load-bearing brackets (when enabled in Labs), run `check_motion`, `check_physics`, or `check_load`.

6. **Export or print only on explicit request**
   - Call `export_model` to write STEP, STL, 3MF, GLB, or dimensioned drawings.
   - Call `send_print` to start a physical 3D printer **only** when the user explicitly confirms they want to print.

## Prerequisites & setup

- Requires the local outprinted desktop app or MCP server configured for your agent (see the [outprinted install guide](https://github.com/outprinted/outprinted/blob/main/docs/install.md)).
- Do not fabricate measurements when fit matters — ask the user for caliper dimensions (or tolerances for mating hardware such as M3 inserts, magnets, or desk thickness) before finalizing geometry.

## Safety & boundaries

- Keep all CAD files, renders, and slicing local to the document folder returned by `open_document`.
- Never trigger `send_print` without explicit user confirmation of the sliced preview, material, and target printer.
- Source & license: [github.com/outprinted/outprinted](https://github.com/outprinted/outprinted) (AGPL-3.0).
