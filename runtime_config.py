"""Portable runtime paths; overrides live in ignored hub.local.json or EDIT_HUB_* env vars."""
import json, os, shutil, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
BASE=ROOT
WORK=ROOT/'.runtime'
try: LOCAL=json.loads((ROOT/'hub.local.json').read_text(encoding='utf-8-sig'))
except FileNotFoundError: LOCAL={}

def path_setting(name,default):
    value=os.environ.get('EDIT_HUB_'+name) or LOCAL.get(name.lower()) or default
    p=Path(value).expanduser()
    return p if p.is_absolute() else ROOT/p

def binary(name,default):
    return path_setting(name,shutil.which(name.lower()) or default)

PYTHON=path_setting('PYTHON',sys.executable)
THREADS=path_setting('THREADS',ROOT/'vendor/threads')
FFMPEG=binary('FFMPEG',WORK/'bin/ffmpeg.exe')
if not FFMPEG.exists() and not (os.environ.get('EDIT_HUB_FFMPEG') or LOCAL.get('ffmpeg')):
    try:
        import imageio_ffmpeg
        FFMPEG=Path(imageio_ffmpeg.get_ffmpeg_exe())
    except ImportError: pass
FFPROBE=binary('FFPROBE',ROOT/'node_modules/ffprobe-static/bin/win32/x64/ffprobe.exe')
MODEL=path_setting('MODEL',WORK/'models/whisper-small')
NODE=binary('NODE',WORK/'bin/node.exe')
CLI=path_setting('HYPERFRAMES_CLI',ROOT/'.agents/skills/hyperframes/scripts/plugin-cli.mjs')
SRT_SOURCE=path_setting('SRT_SOURCE',ROOT/'projects/srt-hyperframes')
DEMO=path_setting('DEMO',ROOT/'projects/demo/output-voice-synced-sfx.mp4')
POSTER=path_setting('POSTER',ROOT/'projects/demo/voice-sync-preview.jpg')

def hyperframes_env():
    e=os.environ.copy()
    e.update(PYTHONUTF8='1',HYPERFRAMES_SKIP_SKILLS='1',HYPERFRAMES_NO_UPDATE_CHECK='1',
             HYPERFRAMES_FFPROBE_PATH=str(FFPROBE),HYPERFRAMES_FFMPEG_PATH=str(FFMPEG),HYPERFRAMES_CACHE_DIR=str(WORK/'hf-cache'),
             HYPERFRAMES_CONFIG_DIR=str(WORK/'hf-config'),HYPERFRAMES_PRODUCER_BROWSER_GPU_MODE='software',
             HYPERFRAMES_CHROME_SANDBOX='0')
    browser=os.environ.get('EDIT_HUB_BROWSER') or LOCAL.get('browser')
    if not browser:
        browser=next(WORK.glob('browser/**/chrome-headless-shell.exe'),None)
    if browser:e['HYPERFRAMES_BROWSER_PATH']=str(browser)
    npm=os.environ.get('EDIT_HUB_NPM_CLI') or LOCAL.get('npm_cli')
    if not npm:
        npm_bin=Path(shutil.which('npm.cmd') or shutil.which('npm') or '.')
        for p in [NODE.parent/'node_modules/npm/bin/npm-cli.js',npm_bin.parent/'node_modules/npm/bin/npm-cli.js',Path(os.environ.get('APPDATA',''))/'npm/node_modules/npm/bin/npm-cli.js']:
            if p.is_file():npm=str(p);break
    if npm:e['npm_execpath']=npm
    e['PATH']=str(NODE.parent)+os.pathsep+str(FFMPEG.parent)+os.pathsep+e.get('PATH','')
    return e
