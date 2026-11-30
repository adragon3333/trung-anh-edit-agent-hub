"""Restore only manifest-listed original files, checking SHA256 before installation."""
from pathlib import Path
import hashlib,json,shutil,sys,zipfile
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'context/original-media-manifest.json').read_text(encoding='utf-8'))
with zipfile.ZipFile(sys.argv[1]) as archive:
    expected={row['file'] for row in manifest['files']}
    if set(archive.namelist())!=expected:raise ValueError('Unexpected archive entries')
    for row in manifest['files']:
        dest=(root/row['restore_to']).resolve()
        if not dest.is_relative_to((root/'media/original').resolve()):raise ValueError('Unsafe destination')
        dest.parent.mkdir(parents=True,exist_ok=True)
        temp=dest.with_suffix(dest.suffix+'.partial')
        with archive.open(row['file']) as src,temp.open('wb') as out:shutil.copyfileobj(src,out)
        with temp.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
        if temp.stat().st_size!=row['bytes'] or digest!=row['sha256']:raise ValueError('Hash mismatch: '+row['file'])
        temp.replace(dest)
        print('Verified:',dest.relative_to(root),flush=True)
