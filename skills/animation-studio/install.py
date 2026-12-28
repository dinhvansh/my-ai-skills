"""Install the pinned animation skills without modifying existing directories."""
import argparse
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENDOR = HERE.parents[1] / "vendor" / "animation"


def sources():
    yield HERE
    yield VENDOR / "claude-animated-shorts"
    for name in [
        "threejs-fundamentals",
        "threejs-geometry",
        "threejs-materials",
        "threejs-lighting",
        "threejs-textures",
        "threejs-animation",
        "threejs-loaders",
        "threejs-shaders",
        "threejs-postprocessing",
        "threejs-interaction",
        "threejs-performance",
        "threejs-react-three-fiber",
        "threejs-asset-pipeline",
        "threejs-webxr",
        "threejs-labels",
        "threejs-physics",
        "threejs-audio",
        "threejs-exporters"
    ]:
        yield VENDOR / "threejs-skills" / "skills" / name
    yield VENDOR / "claude-video/skills/watch"
    yield VENDOR / "rea-video/skills/rea-video"
    yield VENDOR / "cinematic-skills/skills/shot-director"
    yield VENDOR / "skills/skills/webapp-testing"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--check", action="store_true", help="validate only")
    args = parser.parse_args()
    root = args.destination.expanduser().resolve()
    plan = {}
    for src in sources():
        name = "cartoon-3d-short" if src.name == "claude-animated-shorts" else src.name
        doc = src / "SKILL.md"
        if not doc.is_file() or "name: " + name not in doc.read_text(encoding="utf-8").splitlines():
            parser.error(f"Missing or invalid {doc}. Initialize the pinned submodules first.")
        if src == root or src in root.parents:
            parser.error(f"Destination inside source: {src}")
        dst = root / name
        if dst in plan or dst.exists() or dst.is_symlink():
            parser.error(f"Destination already exists: {dst}")
        plan[dst] = src
    if not args.check:
        for dst, src in plan.items():
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", ".venv", "node_modules"))
            if src.parent.name == "skills" and (src.parent.parent / "LICENSE").is_file():
                shutil.copy2(src.parent.parent / "LICENSE", dst / "UPSTREAM-LICENSE.txt")
    print("Checked" if args.check else "Installed", len(plan), "skills:", root)


if __name__ == "__main__":
    main()
