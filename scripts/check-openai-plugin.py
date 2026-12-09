"""Check a staged OpenAI plugin-template package before it is zipped.

Usage: python3 scripts/check-openai-plugin.py <package directory>

It checks the rules OpenAI's submission page states that the Agent Plugins
schema does not: the files the manifest names exist, the review has five
positive and three negative cases, the template declares one MCP server whose
example URL matches its URL template, and the listing text fits its limits.
"""

import json
import pathlib
import re
import sys

LIMITS = {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}
REQUIRED = ("category", "websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL")


def check(stage: pathlib.Path) -> list[str]:
    errors = []
    plugin = json.loads((stage / "plugin.json").read_text())
    name = plugin.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("plugin.json: name must be lowercase letters, numbers and single hyphens, at most 64")
    for key in ("$schema", "version"):
        if not plugin.get(key):
            errors.append(f"plugin.json: missing {key}")

    openai = plugin.get("extensions", {}).get("com.openai", {})
    interface = openai.get("interface", {})
    for key, limit in LIMITS.items():
        if not interface.get(key):
            errors.append(f"interface: missing {key}")
        elif len(interface[key]) > limit:
            errors.append(f"interface: {key} is {len(interface[key])} characters, limit {limit}")
    for key in REQUIRED:
        if not interface.get(key):
            errors.append(f"interface: missing {key}")
    for key in ("composerIcon", "logo"):
        if not (stage / interface.get(key, "missing")).is_file():
            errors.append(f"interface: {key} names no file")
    onboarding = openai.get("onboardingSkill")
    if onboarding and not (stage / onboarding).is_file():
        errors.append("onboardingSkill names no file")

    cases = openai.get("review", {}).get("test_cases", {})
    positive, negative = cases.get("positive", []), cases.get("negative", [])
    if len(positive) != 5 or len(negative) != 3:
        errors.append(f"review: {len(positive)} positive and {len(negative)} negative cases, need 5 and 3")
    for case in positive:
        for key in ("description", "prompt", "tools_triggered", "expected_behavior"):
            if not case.get(key):
                errors.append(f"positive case {case.get('description')!r}: missing {key}")
    for case in negative:
        for key in ("description", "prompt"):
            if not case.get(key):
                errors.append(f"negative case {case.get('description')!r}: missing {key}")

    servers = json.loads((stage / "mcp.json").read_text()).get("mcpServers", {})
    if len(servers) != 1:
        errors.append(f"mcp.json: {len(servers)} servers, a plugin template declares exactly one")
    for name, server in servers.items():
        url = server.get("url", "")
        templates = server.get("extensions", {}).get("com.openai", {}).get("urlTemplates", [])
        if not templates:
            errors.append(f"mcp.json {name}: no urlTemplates")
        for value in [url, *templates]:
            if not value.startswith("https://"):
                errors.append(f"mcp.json {name}: {value} is not HTTPS")
        patterns = [
            re.sub(r"\\\{[A-Za-z][A-Za-z0-9_]*\\\}", "[^/.]+", re.escape(template))
            for template in templates
        ]
        if not any(re.fullmatch(pattern, url) for pattern in patterns):
            errors.append(f"mcp.json {name}: url {url} matches no URL template")
    return errors


if __name__ == "__main__":
    found = check(pathlib.Path(sys.argv[1]))
    for error in found:
        print(error, file=sys.stderr)
    sys.exit(1 if found else 0)
