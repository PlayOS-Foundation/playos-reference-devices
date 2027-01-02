# playos-reference-devices

Operational hardware notes and per-device profiles for PlayOS devices and SDK
targets. The PlayOS OS itself is built by
[`playos-refdistro`](https://github.com/PlayOS-Foundation/playos-refdistro) from
Buildroot (musl, static `playos-init`, Linux 7.4, wlroots compositor, Raylib
shell). This repository does not build the OS image.

Device contracts are specified in [`playos-spec`](https://github.com/PlayOS-Foundation/playos-spec).

## Devices

| Device | Kind | Build target | Status | Folder |
|---|---|---|---|---|
| ASUS ROG Ally | Runtime Device | `playos_ally_defconfig` / `playos_ally_production_defconfig` | Primary reference device — dev + production images, active hardware validation | [`rog-ally/`](rog-ally/README.md) |
| Generic Desktop / VM | Desktop / VM | `playos_qemu_x86_64_defconfig` (QEMU/OVMF) | QEMU is the CI/development target; desktop hardware untested | [`generic-desktop/`](generic-desktop/README.md) |
| ASUS Ultrabook | Runtime device (x86_64, NVIDIA dGPU) | `playos_intel_pc_defconfig` (Intel target) | Profile only — bring-up not validated | [`asus-ultrabook/`](asus-ultrabook/README.md) |

## Device profiles

Each device folder carries a `device-profile.toml` (RFC-0006, TOML) that
declares the device's input nodes, display defaults and capability set
(`input.touch`, `display.brightness`, `power.battery`, etc.).

**Current status:** v1 contract implemented (Sprint 86): every profile carries
`schema_version = 1` and validates against
[`playos-spec/schemas/device-profile-v1.json`](../playos-spec/schemas/device-profile-v1.json)
using the normative
[`device-profiles.md`](../playos-spec/src/device-profiles.md) contract.

Profiles are still **metadata only**: they are not consumed by `playos-init`,
`playos-shell`, `playos-compositor`, `playos-refdistro` or the SDK at build or
runtime. The running OS uses build-target board configs plus runtime capability
probing (battery, thermal, backlight, EDID, controller, touch). Build-time export
is Sprint 87, runtime loading is Sprint 88 and consumer migration is Sprint 89.

Validate every profile (and the invalid fixtures) with:

```sh
python3 tools/validate-device-profiles.py
python3 tools/validate-device-profiles.py --self-test
```

## Layout

```text
rog-ally/
  device-profile.toml          ROG Ally capabilities/input/display profile
  README.md                    device notes and validation gates
  alpine/                      LEGACY Alpine dev-host netboot notes (not the OS image)
  packages.x86_64, setup.sh, build.sh, session/   LEGACY Alpine host kit
asus-ultrabook/
  device-profile.toml          NVIDIA laptop profile
  README.md
generic-desktop/
  device-profile.toml          keyboard+mouse desktop/VM profile
  README.md
```

## Building and running PlayOS

Use [`playos-refdistro`](https://github.com/PlayOS-Foundation/playos-refdistro)
for the OS and [`playos-tools`](https://github.com/PlayOS-Foundation/playos-tools)
for the SDK/dev companion (`playos-dev`). The `rog-ally/alpine/` directory and
the Alpine `setup.sh`/`packages.x86_64` kit are retained only as historical
reference for an earlier development-host bring-up path; do not extend them.

## License

Licensed under **CC BY 4.0** — see [`LICENSE`](LICENSE): for docs; device profiles, fixtures and scripts are MIT (`LICENSE-CODE`).
