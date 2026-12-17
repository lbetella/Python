if __name__ == "__main__":
    print("\nREAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")
    missing = False
    try:
        import pandas  # type: ignore[import-untyped]
        print(f"[OK] pandas ({pandas.__version__}) - Data manipulation ready")
    except ImportError:
        print("[MISSING] pandas")
        missing = True
    try:
        import numpy
        print(f"[OK] numpy ({numpy.__version__}) - "
              "Numerical computation ready")
    except ImportError:
        print("[MISSING] numpy")
        missing = True
    if missing:
        print("\nMissing dependencies detected. Install them with:")
        print("  pip: pip install -r ex0/requirements.txt")
        print("  Poetry: poetry install")
    print("\npip vs Poetry:")
    print("  requirements.txt declares what to install; pip resolves it at"
          " install time.")
    print("  pyproject.toml declares the same constraints, and Poetry"
          " pins the resolved")
    print("  versions in poetry.lock so every install is identical.")
    if not missing:
        print("\nAll reagents present and accounted for.")
