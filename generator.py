import os
import re
import json
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def generate_tests(code: str, language: str = "python") -> dict:
    """Takes a function or API endpoint and generates test cases using Claude."""

    system = (
        "You are a test generation engine. You output ONLY valid JSON. "
        "No markdown. No backticks. No explanation. No Python expressions in values. "
        "All input and expected_output values must be simple strings or numbers. "
        "All assertion values must be valid Python one-liners using only the variable 'result'. "
        "Never use single quotes inside JSON string values."
    )

    prompt = (
        "Generate test cases for this code:\n\n"
        + code
        + "\n\nReturn a JSON object with these exact keys:\n"
        "- function_name: string\n"
        "- summary: string\n"
        "- test_cases: list of objects, each with: name, category, description, input, expected_output, assertion\n"
        "Categories must be one of: happy_path, edge_case, error_case, security\n"
        "Generate at least 6 test cases."
    )

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=2000,
        system=system,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()
    start = raw.find("{")
    end = raw.rfind("}") + 1

    if start == -1 or end == 0:
        return {
            "function_name": "unknown",
            "summary": "Failed to parse response",
            "test_cases": []
        }

    clean = raw[start:end]
    clean = clean.replace(": None", ": null").replace(":None", ":null")
    clean = clean.replace(": True", ": true").replace(": False", ": false")
    import re
    clean = re.sub(r'"[^"]*"\s*\*\s*\d+', '"placeholder"', clean)

    try:
        return json.loads(clean)
    except json.JSONDecodeError:
        return {
            "function_name": "unknown",
            "summary": "Failed to parse response",
            "test_cases": []
        }


def generate_pytest_file(code: str, result: dict) -> str:
    """Takes generated test cases and writes a ready-to-run pytest file."""

    test_cases = result.get("test_cases", [])

    lines = []
    lines.append("import pytest")
    lines.append("")
    lines.append("# -- Code Under Test --")
    lines.append(code)
    lines.append("")
    lines.append("")
    lines.append("# -- Generated Test Cases --")
    lines.append("")

    for tc in test_cases:
        name = tc.get("name", "test_case").replace(" ", "_").lower()
        description = tc.get("description", "")
        category = tc.get("category", "")
        assertion = tc.get("assertion", "assert True")

        lines.append(f"def test_{name}():")
        lines.append(f'    """[{category.upper()}] {description}"""')
        lines.append(f"    {assertion}")
        lines.append("")

    return "\n".join(lines)