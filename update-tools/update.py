import subprocess
import sys
import tomllib
from pathlib import Path

LIST = Path.home() / ".agents" / "tools.toml"


def git(folder: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode:
        raise RuntimeError((done.stderr or done.stdout).strip())
    return done.stdout.strip()


def pull(folder: Path) -> str:
    git(folder, "pull", "--quiet", "--ff-only")
    return f"at {git(folder, 'rev-parse', '--short', 'HEAD')}"


def bump(folder: Path) -> str:
    skills = folder / "skills"
    pull(folder)
    git(folder, "submodule", "update", "--init", "skills")
    git(skills, "fetch", "--quiet", "origin")
    git(skills, "checkout", "--quiet", "--detach", "origin/master")
    changed = git(folder, "diff", "HEAD", "--name-only", "--ignore-submodules=dirty", "--", "skills")
    if changed:
        git(folder, "commit", "--quiet", "-m", "Update skills submodule", "--", "skills")
    # A pointer that differs from upstream is left over from a push that failed.
    if changed or git(folder, "diff", "@{u}", "HEAD", "--name-only", "--ignore-submodules=dirty", "--", "skills"):
        git(folder, "push", "--quiet")
        return f"skills at {git(skills, 'rev-parse', '--short', 'HEAD')}, pushed"
    return f"skills at {git(skills, 'rev-parse', '--short', 'HEAD')}, unchanged"


def main() -> int:
    try:
        listed = tomllib.loads(LIST.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("STOPPED. Missing ~/.agents/tools.toml; create it with pull and skills_inside lists.", file=sys.stderr)
        return 1
    except (OSError, UnicodeError, tomllib.TOMLDecodeError):
        print("STOPPED. Cannot read ~/.agents/tools.toml; check its permissions, UTF-8 encoding, and TOML syntax.", file=sys.stderr)
        return 1
    for key in ("pull", "skills_inside"):
        if key not in listed:
            print(f"STOPPED. ~/.agents/tools.toml is missing the '{key}' key; add a list of folders (or []).", file=sys.stderr)
            return 1
        if not isinstance(listed[key], list) or not all(isinstance(name, str) for name in listed[key]):
            print(f"STOPPED. '{key}' in ~/.agents/tools.toml must be a list of folder strings.", file=sys.stderr)
            return 1
    failed = 0
    for step, names in ((pull, listed["pull"]), (bump, listed["skills_inside"])):
        for name in names:
            try:
                print(f"{name}: {step(Path(name).expanduser())}")
            except RuntimeError as error:
                failed = 1
                print(f"{name}: STOPPED. {error}")
    return failed


if __name__ == "__main__":
    sys.exit(main())
