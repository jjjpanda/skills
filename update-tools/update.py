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
    if git(folder, "diff", "HEAD", "--name-only", "--ignore-submodules=dirty", "--", "skills"):
        git(folder, "commit", "--quiet", "-m", "Update skills submodule", "--", "skills")
    git(folder, "push", "--quiet")
    return f"skills at {git(skills, 'rev-parse', '--short', 'HEAD')}, pushed"


def main() -> int:
    listed = tomllib.loads(LIST.read_text(encoding="utf-8"))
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
