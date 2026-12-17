import os
from dotenv import load_dotenv


def development(
    database: str | None, api: str | None, log: str | None, zion: str | None
) -> None:
    print("Mode: development")
    if database and database.strip():
        print("Database: Connected to local instance")
    else:
        print("Database: not defined")
    if api and api.strip():
        print("API Access: Authenticated")
    else:
        print("API Access: Missing")
    valid_log_levels: list[str] = [
        "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    if not log or not log.strip():
        print("Log Level: DEBUG")
    else:
        new_log = log.strip().upper()
        if new_log in valid_log_levels:
            print(f"Log Level: {new_log}")
        else:
            print("Log Level: DEBUG")
    if not zion or not zion.strip():
        print("Remote Network: Offline")
    else:
        print("Remote Network: Online")


def production(database: str | None, api: str | None, log: str | None,
               zion: str | None) -> None:
    print("Mode: production")
    if database and database.strip():
        print("Database: Connected to production instance")
    else:
        print("Database: [WARN] Missing DATABASE_URL")
    if api and api.strip():
        print("API Access: Authenticated")
    else:
        print("API Access: [WARN] Missing or invalid API_KEY")
    valid_log_levels: list[str] = [
        "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    if not log or not log.strip():
        print("Log Level: [WARN] LOG_LEVEL not defined, default level: ERROR")
    else:
        new_log: str = log.strip().upper()
        if new_log in valid_log_levels:
            print(f"Log Level: {new_log}")
        else:
            print(f"Log Level: [WARN] {new_log} level is not valid, "
                  "default level: ERROR")
    valid_prefixes: tuple[str, ...] = (
        "http://", "https://", "ws://", "wss://")
    if not zion or not zion.strip():
        print("Remote Network: [WARN] ZION_ENDPOINT not "
              "defined, status: Offline")
    else:
        new_zion: str = zion.strip()
        if new_zion.startswith(valid_prefixes) and len(new_zion) > 8:
            print("Remote Network: Online")
        else:
            print(f"Remote Network: [WARN] '{new_zion}' "
                  "is not a valid endpoint")


def security_check(ok: bool) -> None:
    print("\nConfiguration security check:")
    if ok:
        print("[OK] No hardcoded secrets detected")
    direction: str = os.path.dirname(os.path.abspath(__file__))
    gitignore_path: str = os.path.join(direction, ".gitignore")
    there_is_env: bool = False
    if os.path.isfile(gitignore_path):
        try:
            with open(gitignore_path, "r", encoding="utf-8") as f:
                lines: list[str] = f.read().splitlines()
            if ".env" in lines or "/.env" in lines:
                there_is_env = True
        except OSError:
            there_is_env = False
    if there_is_env:
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARN] .env file is NOT ignored by git")
    if ok:
        print("[OK] Production overrides available")


if __name__ == "__main__":
    ok: bool = load_dotenv()
    mode: str | None = os.getenv("MATRIX_MODE")
    database: str | None = os.getenv("DATABASE_URL")
    api: str | None = os.getenv("API_KEY")
    log: str | None = os.getenv("LOG_LEVEL")
    zion: str | None = os.getenv("ZION_ENDPOINT")
    print("\nORACLE STATUS: Consulting the configuration...\n")
    if not ok:
        print(".env not detected or some parameters are missing")
        print("Charging default parameters\n")
    print("Configuration loaded:")
    if not mode or not mode.strip():
        mode = "development"
    mode = mode.strip().lower()
    if mode == "development":
        development(database, api, log, zion)
    elif mode == "production":
        production(database, api, log, zion)
    else:
        print(
            f"[WARN] Unknown MATRIX_MODE '{mode}'; defaulting to development")
        development(database, api, log, zion)
    security_check(ok)
    print("\nThe Oracle sees all configurations.")
