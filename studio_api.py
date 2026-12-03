"""Video Studio: local login and project store.

Single-user, loopback-only. The password is stored as a salted PBKDF2 hash in
data/studio/auth.json; sessions are random tokens kept in an HttpOnly cookie.
Projects live in data/studio/projects/<id>/project.json. Deleting a project moves
it to data/studio/trash so nothing is lost by a mis-click.
"""
import hashlib, hmac, json, re, secrets, shutil, signal, subprocess, sys, threading, time, uuid
from pathlib import Path

import os
from runtime_config import ROOT

STUDIO = Path(os.environ.get('EDIT_HUB_STUDIO_DATA') or ROOT / 'data' / 'studio')
PROJECTS = STUDIO / 'projects'
TRASH = STUDIO / 'trash'
AUTH = STUDIO / 'auth.json'
SESSIONS = STUDIO / 'sessions.json'
COOKIE = 'ta_studio'
SESSION_TTL = 30 * 24 * 3600
PBKDF2_ROUNDS = 310_000
LOCK = threading.RLock()
FAILED = {'count': 0, 'until': 0.0}

DURATIONS = (15, 30, 45, 60)
ASPECTS = ('9:16', '1:1', '16:9')
TONES = ('chan-that', 'hai-huoc', 'chuyen-gia', 'nhanh-gon')
KINDS = ('review-oneshot',)
# Pipeline stages shown in the UI; later phases fill them in.
STAGES = ('product', 'script', 'shots', 'voice', 'assemble')


class AuthError(Exception):
    pass


def _save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')
    tmp.replace(path)


def _load(path, default):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return default


def _hash(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, PBKDF2_ROUNDS).hex()


def configured():
    return AUTH.exists()


def setup(password):
    with LOCK:
        if configured():
            raise ValueError('Mật khẩu đã được tạo. Hãy đăng nhập.')
        _check_strength(password)
        salt = secrets.token_bytes(16)
        _save(AUTH, {'salt': salt.hex(), 'hash': _hash(password, salt), 'rounds': PBKDF2_ROUNDS, 'created': time.time()})
        return _new_session()


def login(password):
    with LOCK:
        now = time.time()
        if FAILED['until'] > now:
            raise AuthError(f'Sai quá nhiều lần. Thử lại sau {int(FAILED["until"] - now) + 1} giây.')
        auth = _load(AUTH, None)
        if not auth:
            raise ValueError('Chưa tạo mật khẩu Studio.')
        ok = hmac.compare_digest(_hash(password or '', bytes.fromhex(auth['salt'])), auth['hash'])
        if not ok:
            FAILED['count'] += 1
            if FAILED['count'] >= 5:
                FAILED['until'] = now + 30
                FAILED['count'] = 0
            raise AuthError('Mật khẩu không đúng.')
        FAILED['count'] = 0
        return _new_session()


def change_password(token, old, new):
    with LOCK:
        if not valid(token):
            raise AuthError('Phiên đăng nhập đã hết hạn.')
        auth = _load(AUTH, None)
        if not hmac.compare_digest(_hash(old or '', bytes.fromhex(auth['salt'])), auth['hash']):
            raise AuthError('Mật khẩu hiện tại không đúng.')
        _check_strength(new)
        salt = secrets.token_bytes(16)
        auth.update(salt=salt.hex(), hash=_hash(new, salt), rounds=PBKDF2_ROUNDS, changed=time.time())
        _save(AUTH, auth)
        # Sign out every other session.
        _save(SESSIONS, {_digest(token): _sessions().get(_digest(token))})


def _check_strength(password):
    if not isinstance(password, str) or len(password) < 6:
        raise ValueError('Mật khẩu cần ít nhất 6 ký tự.')
    if len(password) > 200:
        raise ValueError('Mật khẩu quá dài.')


def _digest(token):
    return hashlib.sha256(token.encode()).hexdigest()


def _sessions():
    now = time.time()
    return {k: v for k, v in _load(SESSIONS, {}).items() if v and v > now}


def _new_session():
    token = secrets.token_urlsafe(32)
    sessions = _sessions()
    sessions[_digest(token)] = time.time() + SESSION_TTL
    _save(SESSIONS, sessions)
    return token


def valid(token):
    if not token or not configured():
        return False
    return _digest(token) in _sessions()


def logout(token):
    with LOCK:
        sessions = _sessions()
        sessions.pop(_digest(token or ''), None)
        _save(SESSIONS, sessions)


def token_from_cookie(header):
    for part in (header or '').split(';'):
        name, _, value = part.strip().partition('=')
        if name == COOKIE:
            return value
    return ''


def cookie_header(token, clear=False):
    if clear:
        return f'{COOKIE}=; Path=/; HttpOnly; SameSite=Strict; Max-Age=0'
    return f'{COOKIE}={token}; Path=/; HttpOnly; SameSite=Strict; Max-Age={SESSION_TTL}'


# ---------- projects ----------

def _project_dir(ident):
    if not re.fullmatch(r'[a-f0-9]{12}', ident or ''):
        raise ValueError('ID dự án không hợp lệ')
    folder = PROJECTS / ident
    if not (folder / 'project.json').is_file():
        raise FileNotFoundError('Không tìm thấy dự án')
    return folder


def _clean_name(name):
    name = re.sub(r'\s+', ' ', str(name or '')).strip()
    if not name:
        raise ValueError('Hãy đặt tên dự án.')
    return name[:120]


def _clean_settings(raw, base=None):
    s = dict(base or {'duration': 30, 'aspect': '9:16', 'tone': 'chan-that'})
    raw = raw or {}
    if 'duration' in raw:
        d = int(raw['duration'])
        if d not in DURATIONS:
            raise ValueError('Độ dài phải là 15, 30, 45 hoặc 60 giây.')
        s['duration'] = d
    if 'aspect' in raw:
        if raw['aspect'] not in ASPECTS:
            raise ValueError('Khổ hình không hỗ trợ')
        s['aspect'] = raw['aspect']
    if 'tone' in raw:
        if raw['tone'] not in TONES:
            raise ValueError('Giọng điệu không hỗ trợ')
        s['tone'] = raw['tone']
    if 'voice' in raw:
        if raw['voice'] not in ('tts', 'upload'):
            raise ValueError('Kiểu giọng đọc không hỗ trợ')
        s['voice'] = raw['voice']
    s.setdefault('voice', 'tts')
    return s


def _summary(p):
    out = {k: p.get(k) for k in ('id', 'name', 'kind', 'created', 'updated', 'settings', 'product_url')}
    folder = PROJECTS / p['id']
    st = read_state(p['id'])
    out['stages'] = st['stages']
    out['running'] = st['running']
    out['thumb'] = f"/api/studio/projects/{p['id']}/file/renders/cover.jpg" if (folder / 'renders/cover.jpg').exists() else None
    return out


def list_projects():
    out = []
    for f in PROJECTS.glob('*/project.json'):
        try:
            out.append(_summary(json.loads(f.read_text(encoding='utf-8'))))
        except (ValueError, KeyError):
            continue
    return sorted(out, key=lambda p: p['updated'], reverse=True)


def create_project(body):
    with LOCK:
        kind = body.get('kind', 'review-oneshot')
        if kind not in KINDS:
            raise ValueError('Loại video không hỗ trợ')
        url = str(body.get('product_url') or '').strip()
        if url and not re.match(r'https?://', url):
            raise ValueError('Link sản phẩm phải bắt đầu bằng http:// hoặc https://')
        ident = uuid.uuid4().hex[:12]
        now = time.time()
        project = {
            'id': ident, 'name': _clean_name(body.get('name')), 'kind': kind,
            'created': now, 'updated': now, 'product_url': url[:2000],
            'settings': _clean_settings(body.get('settings')),
            'notes': str(body.get('notes') or '')[:20000],
        }
        folder = PROJECTS / ident
        folder.mkdir(parents=True)
        for sub in ('media', 'clips', 'audio', 'renders'):
            (folder / sub).mkdir()
        _save(folder / 'project.json', project)
        return project


def get_project(ident):
    folder = _project_dir(ident)
    p = json.loads((folder / 'project.json').read_text(encoding='utf-8'))
    p.pop('stages', None)
    p['state'] = read_state(ident)
    p['product'] = _load(folder / 'product.json', None)
    p['script'] = _load(folder / 'script.json', None)
    base = f'/api/studio/projects/{ident}/file/'
    mtime = lambda f: int((folder / f).stat().st_mtime)
    files = {}
    for rel in ('shots.mp4', 'audio/voice.wav', 'renders/final.mp4', 'renders/cover.jpg', 'renders/post.txt'):
        if (folder / rel).exists():
            files[rel] = f'{base}{rel}?v={mtime(rel)}'
    p['files'] = files
    p['scene_uploads'] = {m.group(1): f.name for f in (folder / 'clips').glob('scene-*.*') if (m := re.match(r'scene-(\d+)\.', f.name))}
    vu = next(iter((folder / 'audio').glob('voice-upload.*')), None)
    bu = next(iter((folder / 'audio').glob('bgm-upload.*')), None)
    p['voice_upload'] = vu.name if vu else None
    p['bgm_upload'] = bu.name if bu else None
    if (folder / 'renders/post.txt').exists():
        p['post'] = (folder / 'renders/post.txt').read_text(encoding='utf-8')
    p['muse_got'] = collect_inbox(ident)
    if p['muse_got']:
        p['state'] = read_state(ident)
    p = {**p, **{k: v for k, v in json.loads((folder / 'project.json').read_text(encoding='utf-8')).items() if k == 'muse_wait'}}
    p.setdefault('muse_wait', [])
    p['scene_uploads'] = {m.group(1): f.name for f in (folder / 'clips').glob('scene-*.*') if (m := re.match(r'scene-(\d+)\.', f.name))}
    p['last_frames'] = {m.group(1): f'{base}clips/{f.name}?v={int(f.stat().st_mtime)}' for f in (folder / 'clips').glob('last-*.jpg') if (m := re.match(r'last-(\d+)\.', f.name))}
    return p


# ---------- Muse: per-scene inbox ----------
VIDEO_EXT = ('.mp4', '.mov', '.webm', '.m4v')


def muse_wait(ident, scene):
    """Remember that the user is making a clip for this scene (1-based) in a Muse window."""
    with LOCK:
        folder = _project_dir(ident)
        p = json.loads((folder / 'project.json').read_text(encoding='utf-8'))
        n = len(range(0, p['settings']['duration'], 10))
        scene = int(scene)
        if not 1 <= scene <= max(n, 1):
            raise ValueError('Cảnh không hợp lệ')
        wait = [x for x in p.get('muse_wait', []) if x != scene] + [scene]
        p['muse_wait'] = wait
        _save(folder / 'project.json', p)
        (folder / 'clips' / 'inbox').mkdir(parents=True, exist_ok=True)
        return wait


def muse_unwait(ident, scene):
    with LOCK:
        folder = _project_dir(ident)
        p = json.loads((folder / 'project.json').read_text(encoding='utf-8'))
        p['muse_wait'] = [x for x in p.get('muse_wait', []) if x != int(scene)]
        _save(folder / 'project.json', p)
        return p['muse_wait']


def collect_inbox(ident):
    """Move finished downloads from clips/inbox to the scenes waiting for them (oldest request first)."""
    folder = _project_dir(ident)
    inbox = folder / 'clips' / 'inbox'
    if not inbox.is_dir():
        return []
    got = []
    with LOCK:
        files = sorted((f for f in inbox.iterdir() if f.is_file() and f.suffix.lower() in VIDEO_EXT
                        and time.time() - f.stat().st_mtime > 2 and f.stat().st_size > 50_000
                        and not (inbox / (f.name + '.crdownload')).exists()), key=lambda f: f.stat().st_mtime)
        if not files:
            return []
        p = json.loads((folder / 'project.json').read_text(encoding='utf-8'))
        n = len(range(0, p['settings']['duration'], 10))
        wait = list(p.get('muse_wait', []))
        for f in files:
            if wait:
                scene = wait.pop(0)
            else:
                have = {int(m.group(1)) for x in (folder / 'clips').glob('scene-*.*') if (m := re.match(r'scene-(\d+)\.', x.name))}
                free = [i for i in range(1, n + 1) if i not in have]
                if not free:
                    break
                scene = free[0]
            for old in (folder / 'clips').glob(f'scene-{scene}.*'):
                old.unlink()
            f.replace(folder / 'clips' / f'scene-{scene}{f.suffix.lower()}')
            got.append({'scene': scene, 'file': f.name})
        p['muse_wait'] = wait
        _save(folder / 'project.json', p)
    if got:
        st = read_state(ident)
        if st['stages'].get('shots') == 'done' and not st.get('running'):
            set_stage(ident, 'shots', 'todo')
            set_stage(ident, 'assemble', 'todo')
    return got


# ---------- pipeline state ----------

def read_state(ident):
    st = _load(PROJECTS / ident / 'state.json', None) or {}
    st.setdefault('stages', {})
    st.setdefault('errors', {})
    for s in STAGES:
        st['stages'].setdefault(s, 'todo')
    pid = st.get('pid')
    alive = False
    if pid:
        try:
            os.kill(pid, 0)
            alive = True
        except OSError:
            alive = False
    st['running'] = alive
    if not alive:
        for k, v in st['stages'].items():
            if v == 'running':
                st['stages'][k] = 'failed'
                st['errors'].setdefault(k, 'Tác vụ bị dừng giữa chừng. Chạy lại bước này.')
    return st


def set_stage(ident, stage, status, error=None):
    with LOCK:
        path = PROJECTS / ident / 'state.json'
        st = _load(path, None) or {'stages': {}, 'errors': {}}
        st.setdefault('stages', {})[stage] = status
        st.setdefault('errors', {})
        if error:
            st['errors'][stage] = error
        elif status in ('running', 'done'):
            st['errors'].pop(stage, None)
        st['current'] = stage if status == 'running' else st.get('current')
        st['updated'] = time.time()
        _save(path, st)


def start_run(ident, steps):
    with LOCK:
        folder = _project_dir(ident)
        steps = [s for s in STAGES if s in steps]
        if not steps:
            raise ValueError('Chọn bước cần chạy')
        if read_state(ident)['running']:
            raise ValueError('Dự án đang chạy. Đợi xong hoặc bấm Dừng.')
        for s in steps:
            set_stage(ident, s, 'queued')
        log = (folder / 'run.log').open('w', encoding='utf-8')
        env = os.environ.copy()
        env['PYTHONUTF8'] = '1'
        env['NUMBA_CACHE_DIR'] = str(ROOT / 'data' / 'numba-cache')
        proc = subprocess.Popen([sys.executable, str(ROOT / 'studio_pipeline.py'), ident, ','.join(steps)], cwd=ROOT, env=env,
                                stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        log.close()
        st = _load(folder / 'state.json', {})
        st.update(pid=proc.pid, steps=steps, started=time.time())
        _save(folder / 'state.json', st)
        threading.Thread(target=proc.wait, daemon=True).start()  # reap the child
        return steps


def cancel_run(ident):
    with LOCK:
        folder = _project_dir(ident)
        st = _load(folder / 'state.json', {})
        pid = st.get('pid')
        if pid:
            try:
                os.killpg(pid, signal.SIGTERM)
            except OSError:
                pass
        for k, v in list(st.get('stages', {}).items()):
            if v in ('running', 'queued'):
                st['stages'][k] = 'todo'
        st['pid'] = None
        _save(folder / 'state.json', st)


def run_log(ident):
    p = _project_dir(ident) / 'run.log'
    return p.read_text(encoding='utf-8', errors='replace')[-6000:] if p.exists() else ''


# ---------- user edits + uploads ----------

def _txt(v, n):
    return re.sub(r'\s+', ' ', str(v or '')).strip()[:n]


def save_product(ident, body):
    with LOCK:
        folder = _project_dir(ident)
        old = _load(folder / 'product.json', None) or {'images': []}
        def put(k, v):
            if old.get(k) != v:
                old[k] = v
                old[f'_edited_{k}'] = True
        for k, n in (('name', 200), ('brand', 80), ('currency', 8)):
            if k in body:
                put(k, _txt(body[k], n))
        if 'description' in body:
            put('description', str(body['description'] or '').strip()[:4000])
        for k in ('price', 'old_price'):
            if k in body:
                v = re.sub(r'[^\d]', '', str(body[k] or ''))
                put(k, float(v) if v else None)
        if 'specs' in body:
            put('specs', [_txt(x, 200) for x in str(body['specs'] or '').split('\n') if x.strip()][:25])
        if 'reviews' in body:
            put('reviews', [_txt(x, 400) for x in str(body['reviews'] or '').split('\n') if x.strip()][:12])
        if 'page_text' in body:
            txt = str(body['page_text'] or '').strip()[:40000]
            if txt != (old.get('page_text') or ''):
                old['page_text'] = txt
                old['page_text_used'] = False
        if 'images' in body:
            keep = [x for x in body['images'] if isinstance(x, str) and re.fullmatch(r'[\w.\-]+\.jpg', x) and (folder / 'media' / x).exists()]
            old['images'] = keep
        old.setdefault('currency', 'VND')
        if old.get('name'):
            old['blocked'] = False
        _save(folder / 'product.json', old)
        if old.get('name') and (not old.get('page_text') or old.get('page_text_used')):
            set_stage(ident, 'product', 'done')
        return old


def save_script(ident, body):
    with LOCK:
        folder = _project_dir(ident)
        sc = _load(folder / 'script.json', None)
        if not sc:
            raise ValueError('Chưa có kịch bản')
        for i, scene in enumerate(body.get('scenes') or []):
            if i < len(sc['scenes']) and isinstance(scene, dict):
                for k, n in (('voice', 600), ('muse_prompt', 800), ('visual', 300)):
                    if k in scene:
                        sc['scenes'][i][k] = str(scene[k] or '').strip()[:n]
        for k in ('pros', 'cons', 'hashtags'):
            if k in body:
                sc[k] = [_txt(x, 60) for x in (body[k] if isinstance(body[k], list) else str(body[k]).split('\n')) if str(x).strip()][:6]
        for k, n in (('verdict_note', 80), ('cta', 60), ('caption', 600), ('title', 120)):
            if k in body:
                sc[k] = str(body[k] or '').strip()[:n]
        if body.get('verdict') in ('buy', 'consider', 'skip'):
            sc['verdict'] = body['verdict']
        sc['edited'] = time.time()
        _save(folder / 'script.json', sc)
        return sc


UPLOADS = {
    'image': ('media', ('.jpg', '.jpeg', '.png', '.webp'), 25 * 1024 ** 2),
    'scene': ('clips', ('.mp4', '.mov', '.webm', '.m4v'), 800 * 1024 ** 2),
    'voice': ('audio', ('.mp3', '.wav', '.m4a', '.aac', '.ogg'), 200 * 1024 ** 2),
    'bgm': ('audio', ('.mp3', '.wav', '.m4a', '.aac', '.ogg'), 200 * 1024 ** 2),
}


def save_upload(ident, kind, index, filename, length, stream):
    folder = _project_dir(ident)
    if kind not in UPLOADS:
        raise ValueError('Loại file không hỗ trợ')
    sub, exts, limit = UPLOADS[kind]
    ext = Path(filename or '').suffix.lower()
    if ext not in exts:
        raise ValueError('Định dạng không hỗ trợ: ' + ', '.join(exts))
    if length > limit:
        raise ValueError(f'File quá lớn (tối đa {limit // 1024 ** 2} MB)')
    tmp = folder / sub / f'.upload-{uuid.uuid4().hex}{ext}'
    with tmp.open('wb') as f:
        remain = length
        while remain:
            b = stream.read(min(1024 * 1024, remain))
            if not b:
                tmp.unlink(missing_ok=True)
                raise ValueError('Upload bị ngắt')
            f.write(b)
            remain -= len(b)
    with LOCK:
        if kind == 'image':
            from PIL import Image
            try:
                im = Image.open(tmp).convert('RGB')
            except Exception:
                tmp.unlink(missing_ok=True)
                raise ValueError('File ảnh không đọc được')
            im.thumbnail((1600, 1600))
            n = 1
            while (folder / sub / f'upload-{n}.jpg').exists():
                n += 1
            name = f'upload-{n}.jpg'
            im.save(folder / sub / name, 'JPEG', quality=90)
            tmp.unlink(missing_ok=True)
            product = _load(folder / 'product.json', None) or {'images': [], 'currency': 'VND'}
            product['images'] = (product.get('images') or []) + [name]
            _save(folder / 'product.json', product)
            return {'name': name}
        if kind == 'scene':
            i = int(index)
            if not 1 <= i <= 6:
                raise ValueError('Số cảnh không hợp lệ')
            for old in (folder / sub).glob(f'scene-{i}.*'):
                old.unlink()
            tmp.replace(folder / sub / f'scene-{i}{ext}')
            return {'name': f'scene-{i}{ext}'}
        if kind in ('voice', 'bgm'):
            for old in (folder / sub).glob(f'{kind}-upload.*'):
                old.unlink()
            tmp.replace(folder / sub / f'{kind}-upload{ext}')
            return {'name': f'{kind}-upload{ext}'}


def remove_upload(ident, kind, index=None):
    folder = _project_dir(ident)
    if kind == 'scene':
        for f in (folder / 'clips').glob(f'scene-{int(index)}.*'):
            f.unlink()
    elif kind in ('voice', 'bgm'):
        for f in (folder / 'audio').glob(f'{kind}-upload.*'):
            f.unlink()
    else:
        raise ValueError('Loại file không hỗ trợ')


FILE_RE = re.compile(r'(media/[\w.\-]+\.jpg|shots\.mp4|audio/voice\.wav|audio/(voice|bgm)-upload\.\w+|clips/scene-\d\.\w+|clips/last-\d\.jpg|renders/(final\.mp4|cover\.jpg|post\.txt))')


def project_file(ident, rel):
    if not FILE_RE.fullmatch(rel or ''):
        raise FileNotFoundError('Không tìm thấy file')
    p = _project_dir(ident) / rel
    if not p.is_file():
        raise FileNotFoundError('Không tìm thấy file')
    return p


def update_project(ident, body):
    with LOCK:
        folder = _project_dir(ident)
        p = json.loads((folder / 'project.json').read_text(encoding='utf-8'))
        if 'name' in body:
            p['name'] = _clean_name(body['name'])
        if 'settings' in body:
            p['settings'] = _clean_settings(body['settings'], p['settings'])
        if 'product_url' in body:
            url = str(body['product_url'] or '').strip()
            if url and not re.match(r'https?://', url):
                raise ValueError('Link sản phẩm phải bắt đầu bằng http:// hoặc https://')
            p['product_url'] = url[:2000]
        if 'notes' in body:
            p['notes'] = str(body['notes'])[:20000]
        p['updated'] = time.time()
        _save(folder / 'project.json', p)
        return p


def trash_project(ident):
    with LOCK:
        folder = _project_dir(ident)
        TRASH.mkdir(parents=True, exist_ok=True)
        target = TRASH / f'{ident}-{int(time.time())}'
        shutil.move(str(folder), str(target))
