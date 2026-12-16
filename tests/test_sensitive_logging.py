"""Regression tests for credential-safe integration logging."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_culligan_logs_do_not_include_config_or_form_data():
    for relative_path in (
        "custom_components/culligan/__init__.py",
        "custom_components/culligan/config_flow.py",
    ):
        tree = ast.parse((ROOT / relative_path).read_text())
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                continue
            if not isinstance(node.func.value, ast.Name) or node.func.value.id != "LOGGER":
                continue

            argument_nodes = [*node.args, *(keyword.value for keyword in node.keywords)]
            for argument in argument_nodes:
                assert "config_entry.data" not in ast.unparse(argument)
                assert not any(
                    isinstance(child, ast.Name)
                    and child.id in {"user_input", "error"}
                    for child in ast.walk(argument)
                )
