import sys
from pathlib import Path

# Add repo root (HW2-BFS) to Python path so `import search` works.
repo_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(repo_root))
