#!/usr/bin/env python3
"""Verify that personal fork patches on my-patches are intact after rebasing.

Checks:
1. `update_auto: false` default in crates/app/src/settings.rs
2. Turkish (`tr` / `Türkçe`) language entry in crates/lang/src/lib.rs
3. `tr` ignored in .typos.toml locale regex
4. Turkish (`tr`) coverage across all 10 locale YAML files (flags any new
   upstream keys that still need translation, and verifies placeholder parity)
5. Recommends keeping `*.pfx` in .gitignore (warning only, does not fail)
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LOCALE_FILES = [
    "crates/remote/locales/remote.yml",
    "crates/app/locales/trash.yml",
    "crates/app/locales/network.yml",
    "crates/core/locales/core.yml",
    "crates/app/locales/first_run.yml",
    "crates/app/locales/workspace.yml",
    "crates/app/locales/menus.yml",
    "crates/app/locales/operations.yml",
    "crates/app/locales/browse.yml",
    "crates/app/locales/settings.yml",
]

key_re = re.compile(r"^([a-zA-Z0-9_.-]+):\s*$")
en_re = re.compile(r"^  en:\s*(.*)$")
tr_re = re.compile(r"^  tr:\s*(.*)$")
ph_re = re.compile(r"%\{[^}]+\}")


def unquote(raw: str) -> str:
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"':
        try:
            return json.loads(raw)
        except Exception:
            return raw[1:-1]
    if len(raw) >= 2 and raw[0] == "'" and raw[-1] == "'":
        return raw[1:-1].replace("''", "'")
    return raw


def main() -> int:
    errors = []
    warnings = []

    # 1. update_auto: false
    settings_path = ROOT / "crates/app/src/settings.rs"
    settings_text = settings_path.read_text(encoding="utf-8")
    if "update_auto: false," not in settings_text:
        errors.append("MISSING PATCH: `update_auto: false,` not found in crates/app/src/settings.rs")
    elif "update_auto: true," in settings_text:
        warnings.append("CHECK: `update_auto: true,` also exists in crates/app/src/settings.rs")

    # 2. Turkish language entry in crates/lang/src/lib.rs
    lang_path = ROOT / "crates/lang/src/lib.rs"
    lang_text = lang_path.read_text(encoding="utf-8")
    if 'code: "tr"' not in lang_text or 'native: "Türkçe"' not in lang_text:
        errors.append("MISSING PATCH: Turkish (`tr` / `Türkçe`) entry missing in crates/lang/src/lib.rs")

    # 3. .typos.toml regex contains tr
    typos_path = ROOT / ".typos.toml"
    typos_text = typos_path.read_text(encoding="utf-8")
    if not re.search(r"extend-ignore-re\s*=\s*\[.*?\btr\b.*?\]", typos_text, re.DOTALL):
        errors.append("MISSING PATCH: `tr` missing from extend-ignore-re in .typos.toml")

    # 4. Locale coverage and placeholder parity
    total_keys = 0
    total_tr = 0
    missing_by_file = {}
    mismatch_count = 0

    for rel in LOCALE_FILES:
        path = ROOT / rel
        if not path.exists():
            errors.append(f"MISSING FILE: {rel}")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        cur_key = None
        cur_en = None
        cur_tr = None
        missing = []

        def flush():
            nonlocal total_keys, total_tr, mismatch_count
            if cur_key is None:
                return
            total_keys += 1
            if cur_tr is None:
                missing.append(cur_key)
                return
            total_tr += 1
            if cur_en is not None:
                en_val = unquote(cur_en)
                tr_val = unquote(cur_tr)
                en_ph = Counter(ph_re.findall(en_val))
                tr_ph = Counter(ph_re.findall(tr_val))
                if en_ph != tr_ph:
                    errors.append(
                        f"PLACEHOLDER MISMATCH in {rel}:{cur_key} en={dict(en_ph)} tr={dict(tr_ph)}"
                    )
                    mismatch_count += 1

        for line in lines:
            km = key_re.match(line)
            if km:
                flush()
                cur_key = km.group(1)
                cur_en = None
                cur_tr = None
                continue
            if cur_key is not None:
                em = en_re.match(line)
                if em:
                    cur_en = em.group(1)
                tm = tr_re.match(line)
                if tm:
                    cur_tr = tm.group(1)
        flush()

        if missing:
            missing_by_file[rel] = missing

    # 5. Recommend keeping *.pfx in .gitignore (warning only)
    gitignore_path = ROOT / ".gitignore"
    has_pfx_ignore = False
    if gitignore_path.exists():
        for line in gitignore_path.read_text(encoding="utf-8").splitlines():
            if line.strip() == "*.pfx":
                has_pfx_ignore = True
                break
    if not has_pfx_ignore:
        warnings.append(
            "RECOMMENDATION: `*.pfx` is missing from .gitignore. Consider adding `*.pfx` "
            "to prevent accidentally committing code-signing private keys."
        )

    print(f"Fork Patch Verification Summary")
    print(f"  update_auto: false   -> {'OK' if not any('update_auto' in e for e in errors) else 'FAIL'}")
    print(f"  lang entry (tr)      -> {'OK' if not any('crates/lang' in e for e in errors) else 'FAIL'}")
    print(f"  .typos.toml (tr)     -> {'OK' if not any('.typos.toml' in e for e in errors) else 'FAIL'}")
    print(f"  .gitignore (*.pfx)   -> {'OK' if has_pfx_ignore else 'WARN'}")
    print(f"  Turkish translations -> {total_tr}/{total_keys} keys ({mismatch_count} placeholder mismatches)")

    if missing_by_file:
        print("\nNew/untranslated Turkish keys (will fall back to English until translated):")
        for rel, keys in missing_by_file.items():
            preview = ", ".join(keys[:5])
            extra = f" (+{len(keys) - 5} more)" if len(keys) > 5 else ""
            warnings.append(f"{rel}: {len(keys)} missing tr key(s): {preview}{extra}")
            print(f"  - {rel}: {len(keys)} missing ({preview}{extra})")

    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print(f"\nERRORS ({len(errors)}):")
        for e in errors:
            print(f"  [FAIL] {e}")
        return 1

    print("\nALL REQUIRED FORK PATCHES INTACT.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
