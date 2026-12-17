import sys
import site
import os


def is_it_venv() -> bool:
    first = sys.prefix
    second = sys.base_prefix
    return first != second


if __name__ == "__main__":
    if is_it_venv():
        print("\nLABORATORY STATUS: The laboratory is sealed")
        print(f"\nCurrent Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You are working in an isolated environment!"
              "\nSafe to install reagents without affecting"
              "\nthe global system.")
        path = site.getsitepackages()
        if path:
            print(f"\nReagent installation path:\n{path[0]}")
        else:
            print("Reagent installation path:\n unknown")
    else:
        print("\nLABORATORY STATUS: You are working in the open")
        print(f"\nCurrent Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print("\nWARNING: You are in the global environment!"
              "\nEvery reagent you install here leaks into the whole system.")
        print("To seal the laboratory, run:\npython3 -m venv lab_env"
              "\nsource lab_env/bin/activate # On Unix"
              "\nlab_env\\Scripts\\activate # On Windows")
        print("\nThen run this program again.")
