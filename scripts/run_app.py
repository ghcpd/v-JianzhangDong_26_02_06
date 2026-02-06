import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.main import main  # noqa: E402

if __name__ == "__main__":
    main()
