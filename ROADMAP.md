# PlayOS Reference Devices — Device Notes and Profiles

Per-device operational notes, `device-profile.toml` metadata and validation
evidence. The OS image is built by `playos-refdistro` (Buildroot).

## ROG Ally (primary runtime device)

| Item | Status |
|---|---|
| Buildroot dev + production targets (`playos-refdistro`) | ✅ |
| Device profile metadata (`device-profile.toml`, v1 validated) | ✅ |
| Dev companion loop (deploy/bench/profile/screenshot) | ✅ |
| Compositor DRM/KMS + Raylib shell + games on device | ✅ validated |
| Profile deployed to image and read at runtime | ⬜ not wired (S87–S89) |
| Device-profile v1 contract/schema in `playos-spec` | ✅ (`src/device-profiles.md`, `schemas/device-profile-v1.json`) |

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

Device profiles follow the v1 contract in `playos-spec/src/device-profiles.md`
(TOML `schema_version = 1`, `[device]` / `[input]` / `[display]` /
`[capabilities]`), validated against
`playos-spec/schemas/device-profile-v1.json` by
`python3 tools/validate-device-profiles.py`. Build export and runtime wiring
are Sprints 87–89.
