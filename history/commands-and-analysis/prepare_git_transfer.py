"""Copy only this chat's deliverables into an independent, portable repository."""
from pathlib import Path
import shutil,json,hashlib,zipfile,re
BASE=Path(__file__).resolve().parent.parent
DEST=BASE/'outputs/trung-anh-edit-agent-hub-git'
DEST.mkdir(exist_ok=True)
SKIP={'.git','node_modules','__pycache__','.cache','.hyperframes','.venv','backups'}
def copy_tree(src,dst,extra=()):
    shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns(*SKIP,*extra))
copy_tree(BASE/'outputs/edit-agent-hub',DEST,('data',))
(DEST/'data').mkdir(exist_ok=True);(DEST/'data/.gitkeep').touch()
for name in ['srt-hyperframes','voice-synced-project']:
    copy_tree(BASE/'outputs'/name,DEST/'projects'/name)
demo=DEST/'projects/demo';demo.mkdir(parents=True,exist_ok=True)
for name in ['output-voice-synced-sfx.mp4','voice-sync-preview.jpg','byus-admin-voice-script.txt','byus-admin-editing-notes.txt','EDIT-AGENT-HUB-PROPOSAL.txt']:
    shutil.copy2(BASE/'outputs'/name,demo/name)
shutil.copy2(BASE/'work/voice-reference.mp3',demo/'voice-reference.mp3')
copy_tree(BASE/'outputs/Gemini-handoff',DEST/'history/gemini-byus')
archive=DEST/'history/commands-and-analysis';archive.mkdir(parents=True,exist_ok=True)
for p in (BASE/'work').iterdir():
    if p.is_file() and p.suffix in ('.py','.cjs','.json','.txt'):
        shutil.copy2(p,archive/p.name)
skills=DEST/'.agents/skills'
for name in ['hyperframes','hyperframes-cli','hyperframes-registry','media-use','ocean-city-hook']:
    copy_tree(Path('C:/Users/Admin/.codex/skills')/name,skills/name)
copy_tree(BASE/'outputs/skills/trunganh-tutorial-motion',skills/'trunganh-tutorial-motion')
# Earshot runtime is vendored with original license, no caches/models/build artifacts.
vendor=DEST/'vendor/earshot'
copy_tree(BASE/'work/earshot/earshot',vendor/'earshot')
for name in ['pyproject.toml','README.md','LICENSE']:
    p=BASE/'work/earshot'/name
    if p.exists():shutil.copy2(p,vendor/name)
# Preserve original manifest order to keep threads-N asset IDs stable.
threads=Path(r'C:/Users/Admin/Documents/Codex/2026-11-04/https-github-com-tamhihihi-threadviral-ver2/work/repo-b')
manifest=json.loads((threads/'assets/library/resources-manifest.json').read_text(encoding='utf-8-sig'))
for a in manifest['assets']:
    if a['kind']=='sound_effect':
        out=DEST/'vendor/threads'/a['local'];out.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(threads/a['local'],out)
out=DEST/'vendor/threads/assets/library/resources-manifest.json'
out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
for name in ['LICENSE','LICENSE.md','README.md','tvcore/procedural.py']:
    p=threads/name
    if p.is_file():
        out=DEST/'vendor/threads'/name;out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,out)
for p in threads.rglob('*'):
    if p.is_file() and ('subtitle' in p.name.lower() or 'caption' in p.name.lower()) and p.suffix in ('.json','.yaml','.py') and not any(s in p.parts for s in SKIP):
        out=DEST/'vendor/threads'/p.relative_to(threads);out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,out)
# Export user/assistant messages only, never system/developer prompts or private reasoning/tool output.
session=Path(r'C:/Users/Admin/.codex/sessions/2026/11/27/rollout-2026-11-27T10-34-03-01a21b11-3b73-7d90-8c5c-4f6156c1c92a.jsonl')
messages=[]
for line in session.open(encoding='utf-8'):
    row=json.loads(line);p=row.get('payload',{})
    if row.get('type')=='event_msg' and p.get('type') in ('user_message','agent_message'):
        content=p.get('message','')
        if content:messages.append({'timestamp':row.get('timestamp'),'role':'user' if p['type']=='user_message' else 'assistant','text':content})
chat=DEST/'context';chat.mkdir(exist_ok=True)
(chat/'conversation.json').write_text(json.dumps(messages,ensure_ascii=False,indent=2),encoding='utf-8')
(chat/'CONVERSATION.md').write_text('# Hội thoại người dùng và trợ lý\n\nXuất các tin nhắn hiển thị; không gồm tool logs, chỉ dẫn hệ thống hoặc suy luận nội bộ. Dừng tại thời điểm đóng gói. Các đường dẫn máy cũ được giữ như lịch sử, không phải cấu hình máy mới.\n\n'+'\n\n'.join(f'## {m["role"]} — {m["timestamp"]}\n\n{m["text"]}' for m in messages),encoding='utf-8')
# Large original recording is a private release asset, not a >100MB Git blob.
release=BASE/'outputs/git-transfer-assets';release.mkdir(exist_ok=True)
raw=Path('C:/Users/Admin/Videos/2026-11-27 15-21-43.mp4')
raw_items=[raw]
for name in ['typo-bds.zip','ve-lo-bds.zip']:
    p=Path('C:/Users/Admin/Downloads')/name
    if p.exists():raw_items.append(p)
rows=[]
with zipfile.ZipFile(release/'original-media.zip','w',compression=zipfile.ZIP_STORED) as z:
    for p in raw_items:
        z.write(p,p.name)
        rows.append({'file':p.name,'restore_to':'media/original/'+p.name,'original_path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest()})
(chat/'original-media-manifest.json').write_text(json.dumps({'release_tag':'transfer-2026-11-30','asset':'original-media.zip','files':rows},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'destination':str(DEST),'messages':len(messages),'original_media':rows,'release_bytes':(release/'original-media.zip').stat().st_size},ensure_ascii=False))
