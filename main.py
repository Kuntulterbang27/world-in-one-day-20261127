from pathlib import Path
import os
import shutil

source = Path(__file__).with_name('news.png')
out_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
out_dir.mkdir(parents=True, exist_ok=True)
destination = out_dir / 'entry.png'
if not source.is_file():
    raise SystemExit('news.png is missing')
shutil.copyfile(source, destination)
print(destination)
