import subprocess
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LIST = Path.home() / ".agents" / "tools.toml"


def git(*args: str) -> tuple[bool, str]:
    done = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return done.returncode == 0, (done.stdout if done.returncode == 0 else done.stderr).strip()


def update(item: tuple[str, str]) -> tuple[bool, str]:
    name, url = item
    folder = Path(name).expanduser()
    if not (folder / ".git").exists():
        ok, text = git("clone", "--recurse-submodules", "--branch", "master", url, str(folder))
        return ok, f"{name}: {'cloned' if ok else f'not cloned. {text}'}"
    _, branch = git("-C", str(folder), "branch", "--show-current")
    if branch != "master":
        return False, f"{name}: left alone, on {branch or 'no branch'} instead of master"
    _, old = git("-C", str(folder), "rev-parse", "--short", "HEAD")
    ok, text = git("-C", str(folder), "-c", "advice.diverging=false", "pull", "--quiet", "--ff-only", "origin", "master")
    if not ok:
        return False, f"{name}: not updated. {text}"
    _, new = git("-C", str(folder), "rev-parse", "--short", "HEAD")
    return True, f"{name}: {'already up to date' if old == new else f'{old} -> {new}'}"


def main() -> int:
    folders = tomllib.loads(LIST.read_text(encoding="utf-8"))["folders"]
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(update, folders.items()))
    print("\n".join(text for _, text in results))
    return 0 if all(ok for ok, _ in results) else 1


if __name__ == "__main__":
    sys.exit(main())
