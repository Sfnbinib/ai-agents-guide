#!/usr/bin/env python3
import sys
import pathlib
import importlib.util


def main() -> int:
    base_dir = pathlib.Path(__file__).parent
    impl_path = base_dir / "1stmodel_Ai_agent.py"
    if not impl_path.exists():
        print(f"Implementation file not found: {impl_path}", file=sys.stderr)
        return 1

    spec = importlib.util.spec_from_file_location("agent_impl", impl_path)
    if spec is None or spec.loader is None:
        print("Failed to create import spec for agent implementation.", file=sys.stderr)
        return 1

    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)  # type: ignore[attr-defined]
    except Exception as e:
        print(f"Error loading agent implementation: {e}", file=sys.stderr)
        return 1

    if hasattr(module, "main"):
        result = module.main()
        return int(result) if isinstance(result, int) else 0

    print("main() not found in 1stmodel_Ai_agent.py", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
