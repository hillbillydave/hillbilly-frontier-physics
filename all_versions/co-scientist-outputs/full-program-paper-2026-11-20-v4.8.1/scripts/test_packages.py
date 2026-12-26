"""Use the established extraction test with current filenames and existing dependencies."""
from pathlib import Path
source=Path(__file__).resolve().parent.parent.parent/'full-program-paper-2026-11-20-v4.8/scripts/test_packages.py'
text=source.read_text().replace('v4.8','v4.8.1').replace('v48','v481')
exec(compile(text,str(Path(__file__).resolve()),'exec'))
