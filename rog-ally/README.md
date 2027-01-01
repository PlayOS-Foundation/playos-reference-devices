# ASUS ROG Ally — PlayOS Reference Device

Primary PlayOS Runtime Device: AMD Ryzen Z1 Extreme (Radeon 780M), 1920×1080
120 Hz panel, xpad-compatible controller, touchscreen, Armoury Crate / Command
Center buttons, battery/thermal/backlight controls.

## OS build path

The authoritative PlayOS image comes from
[`playos-refdistro`](https://github.com/PlayOS-Foundation/playos-refdistro)
(Buildroot, musl, static `playos-init`, Linux 7.4):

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
`power.battery`, `power.battery_limit`, `power.tdp`,
`display.panel_overdrive`, `system.overlay`, and S124 `input.haptics`/
`input.hotplug`). The v1 contract is
`playos-spec/src/device-profiles.md` with schema
`playos-spec/schemas/device-profile-v1.json`.

- **S87 (done):** the Ally images build with `BR2_PLAYOS_DEVICE_PROFILE="rog-ally"`
  and install the normalized `/usr/share/playos/device-profile.json` plus its
  `.sha256` sidecar.
- **S88–S89 (done):** `libplayos` loads the profile and probes capabilities at
  runtime (`playos_device_*`); compositor, shell, overlay and libplayos
  reserved-button/volume mapping consume it with built-in Xbox/ASUS fallbacks.
  S124 adds `input.haptics`/`input.hotplug` probes (`input.gyro` stays
  declared/reserved with no API).

## Validation gates

- [x] Boot to shell on the Ally (Buildroot dev/prod images)
- [x] DRM/KMS display, compositor, Raylib shell
- [x] Controller, touch and OSK input paths
- [x] Game launch/return, storage/per-user profiles, A/B updates
- [x] Dev companion deploy/profile/bench/screenshot loop
- [x] Device profile exported at build time (`/usr/share/playos/device-profile.json`, S87)
- [x] Device profile consumed at runtime (S88/S89)

## Firmware power and ASUS sysfs (Sprint 96)

The Ally kernel enables the mainline 7.4 ASUS WMI stack:
`CONFIG_HOTPLUG_PCI=y`, `CONFIG_ASUS_WMI=y`, `CONFIG_ASUS_NB_WMI=y`,
`CONFIG_ASUS_ARMOURY=y`, with `CONFIG_ASUS_WMI_DEPRECATED_ATTRS` explicitly off
(`CONFIG_SENSORS_ASUS_EC` stays off — desktop-motherboard driver).

Expected sysfs contract (verify on device after the S96 image update):

- `/sys/firmware/acpi/platform_profile_choices` — `quiet balanced performance`
  (only if the Ally firmware exposes `throttle_thermal_policy_dev`).
- `/sys/firmware/acpi/platform_profile` — active firmware thermal policy.
  PlayOS maps Power Save → `quiet`, Balanced → `balanced`, Performance →
  `performance`; `playos-init` writes it best-effort alongside CPU EPP and logs
  `platform_profile=applied|absent|write_failed`. `libplayos` reads it first
  and falls back to EPP when absent/unknown.
- `/sys/class/firmware-attributes/asus-armoury/attributes/` — Armoury surface
  (S98 inventory verified 2026-12-26): `ppt_pl1_spl`, `ppt_pl2_sppt`,
  `ppt_pl3_fppt` (with `*_min`/`*_default`/`*_max`), `mcu_powersave`,
  `charge_mode` and `boot_sound`/`dgpu_disable`; `panel_overdrive` is **absent**
  on this Ally firmware (so the Settings row stays hidden). AC PPT values are
  `7/30/30`, `15/43/43`, `15/53/53`; the DC kernel table is min `7/15/15`,
  default `15/20/25`, max `25/30/35`.
- Battery charge limit: `/sys/class/power_supply/BAT0/charge_control_end_threshold`
  is present (`0644 root`, reads `100`); discover the battery node with the
  attribute at runtime rather than assuming `BAT0`.
- `dmesg` — `asus-wmi`/`asus-armoury` probe lines and the `hid-asus` Ally MCU
  firmware version check (>=319 on Ally 1, >=313 on Ally X).

If the firmware does not expose `platform_profile`, PlayOS keeps the EPP-only
path and records the evidence in the Sprint 96 Result; no file is fabricated.

## Removable microSD card (Sprint 140)

The Ally microSD slot is a **Genesys Logic GL9755** PCIe SD host controller
(`0000:07:00.0`, vendor `0x17a0`, device `0x9755`, class `0x080501`). Kernel 7.4's
`sdhci-pci` already carries `SDHCI_PCI_DEVICE(GLI, 9755, gl9755)` plus the generic
`SYSTEM_SDHCI` class match; the Ally kernel config enables `CONFIG_MMC`,
`CONFIG_MMC_BLOCK`, `CONFIG_MMC_SDHCI`, `CONFIG_MMC_SDHCI_PCI` and `CONFIG_EXFAT_FS`
(all `=y`, modules are off). Before Sprint 140 the whole subsystem was absent, so the
controller enumerated with no driver and there was no `/sys/class/mmc_host` or
`/dev/mmcblk*`.

- **Mount contract:** `playos-init` mounts an inserted card read-only at
  `/run/media/sdcard` (vfat, exFAT or ext4; see `playos-spec/src/architecture.md` §12).
  The card node is `/dev/mmcblk0` (first partition `/dev/mmcblk0p1` when partitioned).
  MMC block devices never set `GENHD_FL_REMOVABLE`, so
  `/sys/block/mmcblk0/removable` reads `0` — presence of the node is the card-present
  signal.
- **State:** `QueryStatus.removable` (`empty`/`mounted`/`ejected`/`unsupported`/`error`),
  `EjectRemovable`, `RemovableStorageChanged` (`playos-spec/src/runtime-ipc.md`).
  Settings → Storage & Saves (`SCREEN_STORAGE`) shows the card and Safe eject.
- **Games:** read-only Landlock rule on `/run/media/sdcard` and
  `playos_storage_get_removable_path()` (libplayos 0.13.0). No capability id is
  declared in `device-profile.toml`: card state is dynamic, not a static capability.
- **Failure symptoms:** `07:00.0` with `driver=` empty means the kernel did not carry
  the MMC symbols (rebuild the kernel / `<pkg>-rebuild`); a card that is present but
  `unsupported` is a filesystem PlayOS does not mount (NTFS and unknown formats are
  rejected; PlayOS never writes or fsck's a card).

## DRM panic diagnostics (Sprint 100)

The Ally kernel enables `CONFIG_DRM_PANIC=y` with `CONFIG_DRM_PANIC_SCREEN="kmsg"` and the
Hi-DPI `FONT_TER16x32` font (plus `FONTS`, `FONT_8x8`, `FONT_8x16`). On a kernel panic while
AMDGPU owns the display, the last kernel panic lines are drawn on the built-in 1080p panel
(local only; `drm.panic_screen=user|kmsg` can override the formatter at boot). `DEBUG_FS`,
`MAGIC_SYSRQ` and `DRM_PANIC_DEBUG` stay off in committed configs.

Safe proof procedure (scratch kernel, never committed): append `CONFIG_DEBUG_FS=y`,
`CONFIG_DRM_PANIC_DEBUG=y`, `CONFIG_MAGIC_SYSRQ=y` and `panic=30` to the cmdline, build with
`FORCE=1 scripts/build-install-kernel.sh ally`, apply a bundle with the scratch boot payload to
the inactive slot, then either write `1` to `/sys/kernel/debug/dri/0/drm_panic_plane_3` (safe
render of the active primary plane) or `echo c > /proc/sysrq-trigger` (real panic; device
reboots after 30 s). Restore the normal bundle afterwards. Device screenshots capture the
shell's own frame, not the DRM scanout plane, so a panel photo is needed for visual proof.

## Legacy Alpine kit

`alpine/`, `packages.x86_64`, `setup.sh`, `build.sh` and `session/` are from an
earlier Alpine development-host bring-up path. They are not the PlayOS image
and are kept only as historical reference; do not extend them.
