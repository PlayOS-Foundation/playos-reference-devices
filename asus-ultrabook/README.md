# ASUS Ultrabook (NVIDIA dGPU) — PlayOS Reference Profile

Profile for an x86_64 laptop with an NVIDIA discrete GPU (Optimus/hybrid
graphics), keyboard and touchpad.

## Status

Reference metadata only — hardware bring-up has not been validated. The closest
build target is the Intel PC target (`playos_intel_pc_defconfig`) in
`playos-refdistro`; GPU support depends on the Buildroot kernel/Mesa package
configuration for the target.

## Device profile

`device-profile.toml` declares keyboard/touchpad input, 1920×1080@60 display
defaults and capabilities (`input.keyboard`, `input.touchpad`, `display.info`,
`display.brightness`, `power.battery`, `system.overlay`). Profiles are metadata
today; the runtime probes hardware capabilities dynamically.

## Validation checklist

- [ ] Build/run `playos_intel_pc_defconfig` image on the device
- [ ] KMS display via iGPU or nouveau
- [ ] Raylib shell renders and keyboard navigation works
- [ ] Samples launch and return to shell
- [ ] Touchpad / brightness / networking validated
