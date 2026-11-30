import sys,json,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from runtime_config import ROOT,PYTHON,FFMPEG,FFPROBE,NODE,CLI,MODEL,THREADS,SRT_SOURCE
result={}
for name,p in [('python',PYTHON),('ffmpeg',FFMPEG),('ffprobe',FFPROBE),('node',NODE)]:
    try:
        r=subprocess.run([str(p),'--version' if name in ('python','node') else '-version'],capture_output=True,text=True,timeout=15)
        result[name]={'ok':r.returncode==0,'path':str(p),'version':(r.stdout+r.stderr).splitlines()[0]}
    except (OSError,subprocess.SubprocessError) as e:result[name]={'ok':False,'path':str(p),'error':str(e)}
result.update(cli=CLI.is_file(),whisper=MODEL.is_dir(),threads_manifest=(THREADS/'assets/library/resources-manifest.json').is_file(),saas=SRT_SOURCE.is_dir(),skills=[p.name for p in (ROOT/'.agents/skills').iterdir() if (p/'SKILL.md').exists()])
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(0 if all(result[k]['ok'] for k in ('python','ffmpeg','ffprobe','node')) and result['cli'] and result['threads_manifest'] and result['saas'] else 1)
