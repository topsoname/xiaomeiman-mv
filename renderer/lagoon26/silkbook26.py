"""Start the same 249 original moments at the same sub-frame instants."""
from pathlib import Path
from functools import lru_cache
import json,hashlib,zipfile,yearbook
path=Path(__file__).resolve().parent/'folio'
@lru_cache(1)
def turn():
 q=json.loads((path/'Silk02-ledger.json').read_text('utf-8'))
 assert q['count']==249 and q['size']==960 and q['source']=='Brine08' and q['stock']=='Opal'
 roll=zipfile.ZipFile(path/'Silk02.zip')
 h=hashlib.sha256()
 for i in range(249):h.update(roll.read(str(i)))
 assert h.hexdigest()==q['output']=='85fbdef98b5861c84b0ce546c9623298fc703f6e6b60df250cce3c932c61c1f8'
 return roll
def install():
 yearbook.frame.cache_clear()
 yearbook.reel=turn
