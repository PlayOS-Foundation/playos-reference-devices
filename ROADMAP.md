# PlayOS Reference Devices — Device Notes and Profiles

Per-device operational notes, `device-profile.toml` metadata and validation
evidence. The OS image is built by `playos-refdistro` (Buildroot).

## ROG Ally (primary runtime device)

| Item | Status |
|---|---|
| Buildroot dev + production targets (`playos-refdistro`) | ✅ |
| Device profile metadata (`device-profile.toml`) | ✅ |
| Dev companion loop (deploy/bench/profile/screenshot) | ✅ |
| Compositor DRM/KMS + Raylib shell + games on device | ✅ validated |
| Profile deployed to image and read at runtime | ⬜ not wired |
| RFC-0006 JSON schema in `playos-spec/schemas/` | ⬜ pending |

Legacy Alpine netboot notes remain under `rog-ally/alpine/` for history only.

## Generic Desktop / VM

| Item | Status |
|---|---|
| `device-profile.toml` (keyboard+mouse) | ✅ |
| QEMU/OVMF image target (`playos_qemu_x86_64_defconfig`) | ✅ CI/development target |
| Physical desktop hardware validation | ⬜ not validated |

## ASUS Ultrabook (NVIDIA dGPU)

| Item | Status |
|---|---|
| `device-profile.toml` | ✅ |
| Intel PC target build (`playos_intel_pc_defconfig`) | builds in CI |
| Device bring-up and validation | ⬜ not validated |

## Profile format

Device profiles follow RFC-0006 (TOML, `[device]` / `[input]` / `[display]` /
`[capabilities]`). The schema `playos-spec/schemas/device-profile.schema.json`
is still to be added to `playos-spec`.
