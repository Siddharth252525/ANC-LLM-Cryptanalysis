#!/usr/bin/env python3
"""Import verified, author-supplied research ZIP parts into this private repository."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
from zipfile import ZipFile
from datetime import datetime, timezone
from collections import Counter
import json

REPO=Path(__file__).resolve().parents[1]
PARTS=[REPO/'incoming'/f'ANC_DATA_PART_{i:02d}.zip' for i in (1,2,3)]
MAX_TOTAL=300*1024*1024
MAX_FILE=40*1024*1024

def main():
    missing=[p.name for p in PARTS if not p.is_file()]
    if missing:
        raise RuntimeError('Upload all three incoming ZIP parts first: '+', '.join(missing))
    pending={}
    total=0
    for part in PARTS:
        with ZipFile(part) as z:
            manifest=json.loads(z.read('SHA256_MANIFEST.json'))
            members=[n for n in z.namelist() if n.startswith('payload/') and not n.endswith('/')]
            if len(members)!=len(manifest):
                raise RuntimeError('Manifest count mismatch in '+part.name)
            for member in members:
                name=member[len('payload/'):]
                path=PurePosixPath(name)
                if not name or name.startswith('/') or '\\' in name or '..' in path.parts or path.parts[0] in ('.git','.github','incoming'):
                    raise RuntimeError('Unsafe archive path: '+name)
                info=z.getinfo(member)
                if info.file_size>MAX_FILE:
                    raise RuntimeError('Oversized archive file: '+name)
                total+=info.file_size
                if total>MAX_TOTAL:
                    raise RuntimeError('Archive uncompressed safety limit exceeded')
                data=z.read(member)
                if sha256(data).hexdigest()!=manifest.get(name):
                    raise RuntimeError('Checksum mismatch: '+name)
                if name in pending:
                    raise RuntimeError('Duplicate destination: '+name)
                pending[name]=data
    clashes=[]
    identical=0
    for name,data in pending.items():
        dest=REPO/name
        if dest.exists():
            if dest.is_file() and sha256(dest.read_bytes()).digest()==sha256(data).digest():
                identical+=1
            else:
                clashes.append(name)
    if clashes:
        raise RuntimeError('No files changed; conflicting existing paths:\n'+'\n'.join(clashes[:50]))
    fresh=0
    for name,data in pending.items():
        dest=REPO/name
        if dest.exists():continue
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(data)
        fresh+=1
    groups=Counter(n.split('/')[0] for n in pending)
    summary=('# Imported Drive archive status\n\n'
        +f'- Imported at UTC: {datetime.now(timezone.utc).isoformat()}\n'
        +f'- SHA-256-verified archive members: {len(pending)}\n'
        +f'- Newly imported files: {fresh}\n'
        +f'- Already identical files: {identical}\n'
        +f'- Uncompressed evidence bytes: {total}\n'
        +'- Original model checkpoints are excluded; raw LLM model/version provenance is incomplete.\n'
        +'- Archive evidence has not been independently re-executed end-to-end.\n'
        +'- Keep this repository private until author-approved public release.\n\n'
        +'## Categories\n\n'
        +''.join(f'- {k}: {v}\n' for k,v in sorted(groups.items())))
    (REPO/'DRIVE_IMPORT_STATUS.md').write_text(summary,encoding='utf-8')
    print(summary)

if __name__=='__main__':
    main()
