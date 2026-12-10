# Main execution script
import os
from pathlib import Path
import shutil

def main():
    src = Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / 'entry.txt'
    shutil.copy(src, dst)

if __name__ == '__main__':
    main()

