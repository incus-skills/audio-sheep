#!/usr/bin/env python3
"""Conformance check: validates MCP tool references against config.

Run: python tests/conformance.py [project_root]
Exit 0 if all checks pass, 1 otherwise.
"""
import sys
import yaml
from pathlib import Path

def check_conformance(root: Path) -> list[str]:
    errors = []

    config_path = root / "mcp" / "config.yaml"
    delegation_path = root / "mcp" / "delegation.yaml"

    if not config_path.exists():
        return ["MISSING: mcp/config.yaml"]
    if not delegation_path.exists():
        return ["MISSING: mcp/delegation.yaml"]

    config = yaml.safe_load(config_path.read_text())
    delegation = yaml.safe_load(delegation_path.read_text())

    servers = config.get("servers", {})
    profiles = {p["name"] for p in delegation.get("delegation", {}).get("profiles", [])}

    for name, server in servers.items():
        for profile in server.get("profiles", []):
            if profile not in profiles:
                errors.append(f"UNKNOWN PROFILE: {profile} (referenced by server {name})")

    for profile in profiles:
        has_server = any(
            profile in s.get("profiles", [])
            for s in servers.values()
        )
        if not has_server:
            errors.append(f"NO SERVERS: profile {profile} has no MCP servers assigned")

    return errors

def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    errors = check_conformance(root)
    if errors:
        print(f"FAIL: {len(errors)} conformance errors:")
        for e in errors:
            print(f"  {e}")
        sys.exit(1)
    else:
        print("PASS: conformance check")
        sys.exit(0)

if __name__ == "__main__":
    main()
