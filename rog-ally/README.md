# ASUS ROG Ally — PlayOS Reference Device

Primary PlayOS Runtime Device: AMD Ryzen Z1 Extreme (Radeon 780M), 1920×1080
120 Hz panel, xpad-compatible controller, touchscreen, Armoury Crate / Command
Center buttons, battery/thermal/backlight controls.

## OS build path

The authoritative PlayOS image comes from
[`playos-refdistro`](https://github.com/PlayOS-Foundation/playos-refdistro)
(Buildroot, musl, static `playos-init`, Linux 6.12.x):

```sh
cd playos-refdistro
make ally-build              # dev rootfs → output/ally
make ally-production-build   # production rootfs → output/ally-production
make ally-dev-usb-image      # live+installer USB image (SSH + devd)
make ally-prod-usb-image     # production live+installer USB image
```

For on-device iteration use the dev companion in `playos-tools/tools/playos-dev`
(`deploy`, `shot`, `logs`, `bench`, `profile`).

## Device profile

`device-profile.toml` declares the hardware contract (input nodes, display
defaults, capabilities such as `input.touch`, `display.brightness`,
`power.battery`, `system.overlay`). It is operational/porting metadata today —
the runtime probes these capabilities dynamically and does not read the TOML
yet. The RFC-0006 JSON schema is pending in `playos-spec/schemas/`.

## Validation gates

- [x] Boot to shell on the Ally (Buildroot dev/prod images)
- [x] DRM/KMS display, compositor, Raylib shell
- [x] Controller, touch and OSK input paths
- [x] Game launch/return, storage/per-user profiles, A/B updates
- [x] Dev companion deploy/profile/bench/screenshot loop
- [ ] Device profile consumed at runtime (`/etc/playos/device-profiles/`)

## Legacy Alpine kit

`alpine/`, `packages.x86_64`, `setup.sh`, `build.sh` and `session/` are from an
earlier Alpine development-host bring-up path. They are not the PlayOS image
and are kept only as historical reference; do not extend them.
