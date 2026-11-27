# CrazyMesh

Connecting repo for Infinity Blip multi-letter crazy modes.

Triggers when the `crazy` argument contains **2 or more letters** (A–Z, case-insensitive), up to 28 letters.

Examples that activate CrazyMesh:
- `AA`, `AH`, `KD`, `OP`, `NE`
- `CRAZY` (C-R-A-Z-Y)
- `INFINITY`, `MESH`, any 2–28 letter string

## What it does

1. Splits the word into individual letters.
2. Generates one planning brief per letter (Edge / Cloud / Controlled / Mesh).
3. Stacks every section (ROLE, TASK, CONTEXT, REASONING SPINE, STRUCTURE, QUALITY, CONSTRAINTS, CORE ETHOS) by simply adding the sentences.
4. Returns **one ultra-huge combined brief** that instructs the host to follow all assigned roles as co-equal lenses.
5. Cost = N × path_base + sum of per-letter crazy surcharges (A is base; B–Z add the surcharge).

Ethos floor is preserved. Still one planning brief. Prepaid ledger only.

## Status

- Logic lives here as the source of truth for the combiner.
- Main product (`pikk-qxbin/MCPqxbin`) already has partial multi-crazy on Edge/Cloud/Controlled (commits 2b25654, 8f5f75d, 17e9198).
- Mesh tool wrapper still single-letter until the next boot update that imports this combiner.
- Railway redeploy of MCPqxbin is required for live multi-letter on the hosted MCP.

## Usage (once live)

```
generate_mesh_prompt(
  goal="...",
  crazy="CRAZY",
  confirm_qx=...,
  num_cubits=...
)
```

Or Edge:
```
generate_optimal_prompt(
  goal="...",
  crazy="AH",
  confirm_qx=...
)
```

## Local test

```bash
python -m crazymesh.combine --word CRAZY --goal "Design the multi-letter feature"
```

## Integration

Import `crazymesh.combine.stack_briefs` from the main server when the `crazy` string length >= 2.
