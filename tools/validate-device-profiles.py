#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Validate PlayOS device-profile.toml files against the v1 schema (Sprint 86).

Usage:
  python3 tools/validate-device-profiles.py [--schema PATH] [--self-test] [FILES...]

With no files, every <device>/device-profile.toml in this repository is checked.
Exit code 0 on success, 1 on validation errors.
"""
import argparse
import os
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python < 3.11
    print("error: Python 3.11+ (tomllib) is required", file=sys.stderr)
    sys.exit(2)


def find_schema(explicit):
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    env = os.environ.get("PLAYOS_DEVICE_PROFILE_SCHEMA")
    if env:
        candidates.append(Path(env))
    root = Path(__file__).resolve().parent.parent
    candidates += [
        root.parent / "playos-spec" / "schemas" / "device-profile-v1.json",
        root / "playos-spec" / "schemas" / "device-profile-v1.json",
        root.parent / "schemas" / "device-profile-v1.json",
    ]
    for c in candidates:
        if c.is_file():
            return c
    print("error: device-profile-v1.json not found; pass --schema PATH "
          "(or checkout playos-spec beside this repository)", file=sys.stderr)
    sys.exit(2)


def load_schema(path):
    try:
        import json
        return json.loads(path.read_text())
    except Exception as exc:
        print(f"error: cannot read schema {path}: {exc}", file=sys.stderr)
        sys.exit(2)


def validate_file(path, schema):
    from jsonschema import Draft7Validator
    errors = []
    try:
        with open(path, "rb") as fh:
            data = tomllib.load(fh)
    except tomllib.TOMLDecodeError as exc:
        return [f"{path}: TOML parse error: {exc}"]
    except OSError as exc:
        return [f"{path}: {exc}"]
    validator = Draft7Validator(schema)
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path)):
        where = "/".join(str(p) for p in err.absolute_path) or "<root>"
        errors.append(f"{path}: {where}: {err.message}")
    return errors


def discover_profiles(root):
    return sorted(root.glob("*/device-profile.toml"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--schema", help="path to device-profile-v1.json")
    ap.add_argument("--self-test", action="store_true",
                    help="validate valid fixtures pass and invalid fixtures fail")
    ap.add_argument("files", nargs="*", help="profile TOML files")
    args = ap.parse_args()

    try:
        import jsonschema  # noqa: F401
    except ModuleNotFoundError:
        print("error: the 'jsonschema' Python package is required "
              "(pip install jsonschema)", file=sys.stderr)
        return 2

    root = Path(__file__).resolve().parent.parent
    schema_path = find_schema(args.schema)
    schema = load_schema(schema_path)

    if args.self_test:
        bad = 0
        valid_dir = root / "fixtures" / "valid"
        invalid_dir = root / "fixtures" / "invalid"
        vfiles = sorted(valid_dir.glob("*.toml"))
        if not vfiles:
            print("error: no valid fixtures found", file=sys.stderr)
            return 2
        for f in vfiles:
            errs = validate_file(f, schema)
            if errs:
                bad += 1
                for e in errs:
                    print(e)
            else:
                print(f"ok   {f.relative_to(root)}")
        ifiles = sorted(invalid_dir.glob("*.toml"))
        if not ifiles:
            print("error: no invalid fixtures found", file=sys.stderr)
            return 2
        for f in ifiles:
            errs = validate_file(f, schema)
            if errs:
                print(f"ok   {f.relative_to(root)} (rejected: {errs[0].split(':', 2)[-1].strip()[:80]})")
            else:
                bad += 1
                print(f"FAIL {f.relative_to(root)}: accepted but should be invalid")
        print(f"self-test: {'FAILED' if bad else 'passed'} "
              f"({len(vfiles)} valid, {len(ifiles)} invalid fixtures)")
        return 1 if bad else 0

    files = [Path(f) for f in args.files] if args.files else discover_profiles(root)
    if not files:
        print("error: no device-profile.toml files found", file=sys.stderr)
        return 2

    failures = 0
    ids = {}
    for f in files:
        errs = validate_file(f, schema)
        if errs:
            failures += len(errs)
            for e in errs:
                print(e)
            continue
        with open(f, "rb") as fh:
            data = tomllib.load(fh)
        pid = data["device"]["id"]
        if pid in ids:
            failures += 1
            print(f"{f}: device/id: duplicate profile id '{pid}' "
                  f"(also in {ids[pid]})")
        else:
            ids[pid] = f
            print(f"ok   {f}  (id={pid}, schema_version={data['schema_version']})")

    if failures:
        print(f"device profiles: {failures} error(s)", file=sys.stderr)
        return 1
    print(f"device profiles: {len(files)} profile(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
