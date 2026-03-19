from pathlib import Path

def print_tree(path, prefix=""):
    for p in sorted(path.iterdir()):
        print(prefix + "├── " + p.name)
        if p.is_dir():
            print_tree(p, prefix + "│   ")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
print(PROJECT_ROOT.name)
print_tree(PROJECT_ROOT)