> **License:** see [`README.md`](README.md) `## License`, `LICENSE` and `NOTICE`/`THIRD_PARTY_NOTICES.md`.

# AGENTS.md — playos-reference-devices

**FIRST:** read [`gen-context.md`](gen-context.md) for the current platform context.

## Purpose

Operational hardware notes, per-device profiles and validation checklists for
PlayOS devices and SDK targets. The PlayOS OS is specified in `playos-spec` and
built with Buildroot by `playos-refdistro`.

## Rules

1. **Spec first.** Device contracts follow `playos-spec`; profile format is
   RFC-0006 TOML (`device-profile.toml`).
2. **Buildroot is the reference OS.** Images come from `playos-refdistro`
   (Buildroot, musl, static `playos-init`, kernel 7.4, wlroots, Raylib).
3. **Legacy Alpine material is retired.** Do not add new Alpine/apk/OpenRC
   instructions; `rog-ally/alpine/`, `packages.x86_64`, `setup.sh`, `build.sh`
   and `session/` are historical reference only.
4. **One device folder per device.**
5. **Capabilities, not assumptions.** Profiles declare touch, battery,
   brightness, vendor buttons, refresh modes and other optional hardware.
6. **Profiles are runtime metadata (S87–S89 wired).** Profiles are exported at
   build time (`/usr/share/playos/device-profile.json`) and consumed by
   `libplayos` and the S89 consumers; capability additions (S124: `input.haptics`,
   `input.hotplug`, `input.gyro`) must stay in schema/exporter lockstep. The v1
   contract is `playos-spec/src/device-profiles.md` and
   `playos-spec/schemas/device-profile-v1.json`. Validate profiles with
   `python3 tools/validate-device-profiles.py`.
7. **Reproducible evidence.** Record image version/tag, kernel/Mesa/firmware
   versions and validation results.
8. **No secrets or personal paths.**

## Device checklist

Each Runtime Device folder should contain:

- `README.md` — hardware notes, build target and validation gates;
- `device-profile.toml` — RFC-0006 input/display/capabilities metadata.
