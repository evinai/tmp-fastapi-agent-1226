"""Count pytest test files and test cases in the workspace and print JSON."""

import ast
import json
import sys
from pathlib import Path

EXCLUDED_DIRS = {".git", ".venv", "venv", "env", "node_modules", "__pycache__", "site-packages"}
E2E_MARKERS = ("e2e", "end_to_end", "end-to-end")


def is_test_file(path: Path) -> bool:
    return path.suffix == ".py" and (path.name.startswith("test_") or path.stem.endswith("_test"))


def is_e2e_file(path: Path) -> bool:
    return any(marker in part.lower() for part in path.parts for marker in E2E_MARKERS)


def count_cases(path: Path) -> int:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return 0
    return sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test")
    )


def find_test_files(root: Path) -> list[Path]:
    return [
        path
        for path in root.rglob("*.py")
        if is_test_file(path) and not EXCLUDED_DIRS.intersection(path.relative_to(root).parts)
    ]


def main(root: Path) -> dict[str, int]:
    total_files = total_cases = e2e_files = e2e_cases = 0
    for path in find_test_files(root):
        cases = count_cases(path)
        total_files += 1
        total_cases += cases
        if is_e2e_file(path.relative_to(root)):
            e2e_files += 1
            e2e_cases += cases
    return {
        "total_files": total_files,
        "total_cases": total_cases,
        "e2e_files": e2e_files,
        "e2e_cases": e2e_cases,
    }


if __name__ == "__main__":
    # Defaults to the workspace root: .github/skills/count-test-skill/scripts -> repo root
    workspace_root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[4]
    print(json.dumps(main(workspace_root.resolve()), indent=2))
