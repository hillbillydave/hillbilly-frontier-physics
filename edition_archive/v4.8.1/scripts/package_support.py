"""Edition-local packaging driver; portable format kit itself needs no sibling edition."""
from pathlib import Path
source=Path(__file__).resolve().parent.parent.parent/'full-program-paper-2026-11-20-v4.8/scripts/package_support.py'
text=source.read_text().replace('v4.8','v4.8.1').replace("version='4.8.0'","version='4.8.1'").replace('frontier-v48','frontier-v481')
exec(compile(text,str(Path(__file__).resolve()),'exec'))
