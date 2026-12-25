# PlayOS Foundation — Device Context

> **Updated:** 2026-12-25
> **Motto:** Write Once. Play Anywhere. Own Everything.
> **License:** Spec = CC-BY-4.0 | Code = MIT/Apache-2.0

## What PlayOS is

PlayOS is an open, specification-first **console-style Linux gaming OS** for
handhelds. It boots into a controller-first game library — no desktop, no
package manager, no general-purpose user accounts. The primary reference device
is the **ASUS ROG Ally (2023)**; **QEMU/x86_64 + OVMF** is the CI/development
target, with Intel PC and minimal SDK emulator targets alongside.

The specification lives in `playos-spec`. Every feature starts as a sprint
document there before implementation.

## Current technology stack

| Layer | Technology |
|---|---|
| Components | C99 (musl-compatible), CMake |
| Reference OS / image build | **Buildroot** (`playos-refdistro`, pinned in `versions.lock`) |
| Init | static `playos-init` (PID 1), A/B slots, 3-strike rollback |
| Kernel | Linux 7.4 (S84 stack: Mesa 26.3.2, linux-firmware 20261124, wlroots 0.20.2) |
| Compositor | `playos-compositor` — wlroots 0.20, DRM/KMS, EGL/GLES2 |
| Shell | `playos-shell` — Raylib 6.0 Wayland/GLES client, OpenXMB UI |
| Platform API | `libplayos` C ABI v1 (`playos-platform-api`) |
| Runtime protocol | canonical Wayland XML + `libplayos-trusted` (`playos-runtime`) |
| Game sandbox | `playos-game` uid/gid 1001, Landlock + seccomp + `NO_NEW_PRIVS` |
| SDK / dev tools | `playos-tools` (musl toolchain, templates, `playos-dev`) |
| Package format | `.gpk` (signed deterministic archive); updates use `.playosb` |
| Device profiles | TOML metadata (`device-profile.toml`), v1 schema + contract (S86); not yet runtime/build-wired (S87–S89) |
| Spec site | mdBook in `playos-spec` |

## Repository map

| Repository | Purpose | Status |
|---|---|---|
| `playos-spec` | Source of truth: architecture, contracts, ADRs, sprint docs, schemas | Active |
| `playos-init` | PID 1: mounts, boot slots, IPC server, supervision, updates, sandbox | Active |
| `playos-compositor` | wlroots compositor: DRM/KMS, scene, foreground state machine, OSK broker | Active |
| `playos-shell` | Controller-first OpenXMB UI (Raylib 6.0), user profiles, settings, media | Active |
| `playos-platform-api` | Public game API `libplayos` | Active |
| `playos-runtime` | Canonical `playos-v1.xml` and trusted control client | Active |
| `playos-refdistro` | Buildroot `br2-external`, defconfigs, images, updates, CI | Active |
| `playos-reference-devices` | Device profiles, hardware notes, validation evidence (this repo) | Active reference metadata |
| `playos-samples` | Reference games/apps built with the SDK | Active |
| `playos-tools` | SDK, templates, dev companion (`playos-dev`) | Active |
| `playos-cloud` | Self-hostable identity/cloud services | Spec-only |
| `playos-marketplace` | Marketplace services/client | Spec-only |
| `playos-foundation` | Website, governance, branding | Active |

## Device profiles today

- Format: TOML per RFC-0006 — `schema_version = 1`, `[device]`, `[input]`, `[display]`, `[capabilities]`.
- Location: `rog-ally/device-profile.toml`, `generic-desktop/device-profile.toml`,
  `asus-ultrabook/device-profile.toml`.
- Role: operational/bring-up metadata and a porting contract. The runtime is
  capability-driven (it probes battery, thermal, backlight, EDID, controller,
  touch) and images are built per target defconfig, so the TOML profiles are
  **not read at runtime yet**.
- Contract: `playos-spec/src/device-profiles.md` + `playos-spec/schemas/device-profile-v1.json`
  (Sprint 86); profiles validate via `python3 tools/validate-device-profiles.py`.
  Build export/runtime wiring remain Sprints 87–89.

## Getting PlayOS running

- Build/flash ROG Ally dev or production image: `playos-refdistro`
  (`make ally-build`, `make ally-dev-usb-image`, `make ally-production-build`).
- QEMU/OVMF development and CI image: `make qemu-build` / `make qemu-run`.
- Device dev loop over SSH: `playos-tools/tools/playos-dev` (`deploy`, `shot`,
  `logs`, `bench`, `profile`).
- Historical Alpine dev-host notes remain under `rog-ally/alpine/` and the
  Alpine `setup.sh`/`packages.x86_64` files; they are not the PlayOS image.
