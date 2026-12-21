# Generic Desktop / VM — PlayOS Reference Profile

Baseline keyboard+mouse profile for desktop PCs and VMs. No controller,
battery or touch required.

## Status

Profile metadata only for desktop hardware. The QEMU/OVMF target
(`playos_qemu_x86_64_defconfig` in `playos-refdistro`) is the CI and development
VM path; physical desktop bring-up is untested.

## Device profile

`device-profile.toml` declares keyboard/mouse input, 1920×1080@60 display
defaults and capabilities (`input.basic`, `input.keyboard`, `input.mouse`,
`display.info`). Profiles are metadata today; the runtime probes hardware
capabilities dynamically.

## Validation checklist

- [ ] QEMU/OVMF boots to shell (`make qemu-build` / `make qemu-run`)
- [ ] Keyboard/mouse navigation works
- [ ] Physical desktop hardware bring-up
