# Gemini 4 Neon on Cloud Reference (Frontier)

Target `gemini-4-neon`: Gemini 4 Neon frontier reference benchmark for the 3D voxel diorama & WebGL z-fighting qualification passes ('The Terraced Aqueduct & Botanical Glasshouse' and 'The Sunken Coral Metro Station'). Engine: Google DeepMind Gemini 4 Neon. Rendered from `stats/gemini-4-neon.json` (2 runs); aggregate tok/s, total (a stream).

## 2026-12-13 17:38: run `20261213-173830-voxel`

Plan voxel, done; served as `Gemini 4 Neon`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Sunken Coral Metro Station | reference | PASS | 6/6 | 0 | 0 | 0 | 36.3 | - |

![The Sunken Coral Metro Station](voxel/gemini-4-neon/sunken-coral-metro.hero.png)

Artifacts: [interactive scene](voxel/gemini-4-neon/sunken-coral-metro.scene.html) · [turntable contact sheet](voxel/gemini-4-neon/sunken-coral-metro.turntable.png).

### checks

| check | result |
|---|---|
| voxel-sunken-coral-metro | pass: 1/1 voxel 'sunken-coral-metro' clean; z-fighting worst=0px, coplanar=0, dup_voxels=0 |

## 2026-12-13 16:56: run `20261213-165617-voxel`

Plan voxel, done; served as `Gemini 4 Neon`.

### voxel

| scene | mode | status | themes | dup voxels | coplanar | max z-fight (px) | orbit delta | tok/s |
|---|---|---|---:|---:|---:|---:|---:|---:|
| The Terraced Aqueduct & Botanical Glasshouse | reference | PASS | 6/6 | 0 | 0 | 0 | 25.3 | - |

![The Terraced Aqueduct & Botanical Glasshouse](voxel/gemini-4-neon/terraced-aqueduct-glasshouse.hero.png)

Artifacts: [interactive scene](voxel/gemini-4-neon/terraced-aqueduct-glasshouse.scene.html) · [turntable contact sheet](voxel/gemini-4-neon/terraced-aqueduct-glasshouse.turntable.png).

### checks

| check | result |
|---|---|
| voxel-terraced-aqueduct-glasshouse | pass: 1/1 voxel 'terraced-aqueduct-glasshouse' clean; z-fighting worst=0px, coplanar=0, dup_voxels=0 |

