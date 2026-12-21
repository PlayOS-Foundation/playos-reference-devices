> **FIRST:** Read [`gen-context.md`](../gen-context.md) before anything else.

# Copilot instructions — playos-reference-devices

Operational hardware notes and `device-profile.toml` metadata for PlayOS
devices and SDK targets. The PlayOS OS is specified in `playos-spec` and built
with Buildroot by `playos-refdistro`. Also read `AGENTS.md`.

## Rules for changes here

1. **Spec first** — device-profile format follows `playos-spec` (RFC-0006).
2. **Buildroot reference OS** — do not add new Alpine/apk/OpenRC instructions;
   legacy Alpine material is historical only.
3. **One folder per device** with README and `device-profile.toml`.
4. **Capabilities, not assumptions** — profiles declare optional hardware.
5. **Profiles are metadata today** — runtime wiring is a separate change.
6. **No secrets / no hard-coded personal paths.**
7. **Shell scripts use LF** and stay executable (see `.gitattributes`).
