"""Muse accounts for the Studio: one isolated Chrome profile per account.

The user signs in themselves in a real Chrome window opened on that profile
(Google sign-in, captcha, OTP all stay with the user). The Studio never sees or
stores a password; it only keeps the profile folder so the session survives.
"Kiểm tra" reopens the profile in headless Chrome and looks at where the Muse
page lands: a login/sign-in URL means the session is gone.

Data: data/studio/muse/{config.json, accounts.json, profiles/<id>/}
"""
import json, os, re, secrets, shutil, signal, socket, subprocess, sys, time
from pathlib import Path

import studio_api as A
from runtime_config import LOCAL

MUSE = A.STUDIO / 'muse'
CONFIG = MUSE / 'config.json'
ACCOUNTS = MUSE / 'accounts.json'
PROFILES = MUSE / 'profiles'
LOGIN_HINT = re.compile(r'(log-?in|sign-?in|sign_in|signup|sign-?up|register|oauth|/auth\b|/auth/|accounts\.google\.|appleid\.apple\.|identity|sso)', re.I)
STATUSES = ('new', 'logging_in', 'needs_check', 'logged_in', 'logged_out', 'error')


class MuseError(ValueError):
    pass


def chrome_path():
    cands = [os.environ.get('EDIT_HUB_CHROME'), LOCAL.get('chrome'),
             '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
             str(Path.home() / 'Applications/Google Chrome.app/Contents/MacOS/Google Chrome'),
             r'C:\Program Files\Google\Chrome\Application\chrome.exe',
             r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
             str(Path(os.environ.get('LOCALAPPDATA', '')) / 'Google/Chrome/Application/chrome.exe'),
             shutil.which('google-chrome') or shutil.which('chromium')]
    for c in cands:
        if c and Path(c).exists():
            return c
    return None


# ---------------------------------------------------------------- config
def get_config():
    c = A._load(CONFIG, {}) or {}
    return {'url': c.get('url', ''), 'name': c.get('name') or 'Muse', 'chrome': bool(chrome_path())}


def save_config(body):
    with A.LOCK:
        c = A._load(CONFIG, {}) or {}
        if 'url' in body:
            url = str(body.get('url') or '').strip()
            if url and not re.match(r'https://[^\s/]+\.[^\s/]+', url):
                raise MuseError('Link Muse phải bắt đầu bằng https:// và là một tên miền hợp lệ.')
            c['url'] = url[:500]
        if 'name' in body:
            c['name'] = A._txt(body.get('name'), 40) or 'Muse'
        A._save(CONFIG, c)
        return get_config()


# ---------------------------------------------------------------- accounts
def _accounts():
    return A._load(ACCOUNTS, []) or []


def _store(items):
    A._save(ACCOUNTS, items)


def _find(items, ident):
    if not re.fullmatch(r'[a-f0-9]{8}', str(ident or '')):
        raise MuseError('Tài khoản không hợp lệ')
    for a in items:
        if a['id'] == ident:
            return a
    raise MuseError('Không tìm thấy tài khoản')


def _profile(ident):
    return PROFILES / ident


def _alive(pid, profile):
    """True when pid is still the Chrome we started on this profile."""
    if not pid:
        return False
    try:
        os.kill(int(pid), 0)
    except (OSError, ValueError):
        return False
    if sys.platform == 'win32':
        return True
    try:
        cmd = subprocess.run(['ps', '-p', str(pid), '-o', 'command='], capture_output=True, text=True, timeout=5).stdout
    except Exception:
        return True
    return str(profile) in cmd


def _view(a):
    a = dict(a)
    a['window_open'] = _alive(a.get('pid'), _profile(a['id']))
    if a.get('status') == 'logging_in' and not a['window_open']:
        a['status'] = 'needs_check'
    a.pop('pid', None)
    for k in ('daily_limit', 'used_today', 'used_day', 'used_total', 'last_used', 'enabled'):
        a.pop(k, None)
    return a


def list_accounts():
    with A.LOCK:
        items = _accounts()
        changed = False
        for a in items:
            if a.get('status') == 'logging_in' and not _alive(a.get('pid'), _profile(a['id'])):
                a['status'], a['pid'], changed = 'needs_check', None, True
        if changed:
            _store(items)
        return {'config': get_config(), 'accounts': [_view(a) for a in items]}


def add_account(body):
    with A.LOCK:
        items = _accounts()
        name = A._txt(body.get('name'), 40)
        if not name:
            raise MuseError('Đặt tên cho tài khoản (ví dụ email hoặc "Muse 1")')
        if any(a['name'].lower() == name.lower() for a in items):
            raise MuseError('Đã có tài khoản trùng tên')
        if len(items) >= 30:
            raise MuseError('Tối đa 30 tài khoản')
        a = {'id': secrets.token_hex(4), 'name': name, 'note': A._txt(body.get('note'), 200),
             'status': 'new', 'status_detail': '', 'created': time.time(), 'last_check': None, 'pid': None, 'project': None}
        items.append(a)
        _store(items)
        return _view(a)


def update_account(ident, body):
    with A.LOCK:
        items = _accounts()
        a = _find(items, ident)
        if 'name' in body:
            name = A._txt(body.get('name'), 40)
            if not name:
                raise MuseError('Tên không được trống')
            if any(x is not a and x['name'].lower() == name.lower() for x in items):
                raise MuseError('Đã có tài khoản trùng tên')
            a['name'] = name
        if 'note' in body:
            a['note'] = A._txt(body.get('note'), 200)
        _store(items)
        return _view(a)


def _stop(pid):
    if not pid:
        return
    try:
        if sys.platform == 'win32':
            subprocess.run(['taskkill', '/PID', str(pid), '/T'], capture_output=True, timeout=10)
        else:
            os.kill(int(pid), signal.SIGTERM)
    except (OSError, ValueError, subprocess.SubprocessError):
        pass


def delete_account(ident):
    with A.LOCK:
        items = _accounts()
        a = _find(items, ident)
        if _alive(a.get('pid'), _profile(ident)):
            _stop(a['pid'])
            time.sleep(1.5)
        items.remove(a)
        _store(items)
    prof = _profile(ident)
    if prof.exists() and prof.resolve().is_relative_to(PROFILES.resolve()):
        shutil.rmtree(prof, ignore_errors=True)
    return {'ok': True}


def _set_download_dir(prof, folder):
    """Point the profile's downloads at folder (Chrome reads this when it starts)."""
    pref = prof / 'Default' / 'Preferences'
    pref.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(pref.read_text(encoding='utf-8'))
    except (FileNotFoundError, ValueError):
        data = {}
    folder.mkdir(parents=True, exist_ok=True)
    data.setdefault('download', {}).update({'default_directory': str(folder), 'prompt_for_download': False, 'directory_upgrade': True})
    data.setdefault('savefile', {})['default_directory'] = str(folder)
    pref.write_text(json.dumps(data), encoding='utf-8')


def open_login(ident, project=None):
    cfg = get_config()
    if not cfg['url']:
        raise MuseError('Chưa có link Muse. Điền link ở ô “Link Muse” phía trên rồi lưu.')
    chrome = chrome_path()
    if not chrome:
        raise MuseError('Không tìm thấy Google Chrome. Cài Chrome hoặc đặt "chrome" trong hub.local.json.')
    with A.LOCK:
        items = _accounts()
        a = _find(items, ident)
        prof = _profile(ident)
        if _alive(a.get('pid'), prof):
            if project and a.get('project') == project:
                v = _view(a)
                v['already_open'] = True
                return v
            raise MuseError('Cửa sổ Chrome của tài khoản này đang mở cho việc khác. Đóng nó (nút “Xong, đóng cửa sổ” ở trang Tài khoản Muse) rồi thử lại.')
        prof.mkdir(parents=True, exist_ok=True)
        # Downloads land in the project's inbox, where the Studio picks them up per scene.
        _set_download_dir(prof, A.PROJECTS / project / 'clips' / 'inbox' if project else MUSE / 'downloads')
        kw = {'stdout': subprocess.DEVNULL, 'stderr': subprocess.DEVNULL, 'stdin': subprocess.DEVNULL}
        if sys.platform != 'win32':
            kw['start_new_session'] = True
        p = subprocess.Popen([chrome, f'--user-data-dir={prof}', '--no-first-run', '--no-default-browser-check',
                              '--new-window', cfg['url']], **kw)
        a['pid'], a['project'] = p.pid, project
        if not project or a.get('status') != 'logged_in':
            a['status'], a['status_detail'] = 'logging_in', 'Đang mở cửa sổ đăng nhập'
        _store(items)
        return _view(a)


def close_window(ident):
    with A.LOCK:
        items = _accounts()
        a = _find(items, ident)
        if _alive(a.get('pid'), _profile(ident)):
            _stop(a['pid'])
        a['pid'] = None
        if a.get('status') == 'logging_in':
            a['status'] = 'needs_check'
        _store(items)
    time.sleep(1.5)  # let Chrome flush cookies before a check reads the profile
    return list_accounts()


def _free_port():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def _probe(chrome, prof, url, wait=20):
    """Open url headless on the profile; return (final_url, title)."""
    import requests
    port = _free_port()
    kw = {'stdout': subprocess.DEVNULL, 'stderr': subprocess.DEVNULL, 'stdin': subprocess.DEVNULL}
    if sys.platform != 'win32':
        kw['start_new_session'] = True
    p = subprocess.Popen([chrome, '--headless=new', f'--user-data-dir={prof}', f'--remote-debugging-port={port}',
                          '--remote-debugging-address=127.0.0.1', '--no-first-run', '--no-default-browser-check',
                          '--disable-gpu', '--window-size=1280,900', url], **kw)
    seen, stable, last = None, 0, (url, '')
    try:
        end = time.time() + wait
        while time.time() < end:
            time.sleep(1)
            try:
                pages = [x for x in requests.get(f'http://127.0.0.1:{port}/json/list', timeout=2).json() if x.get('type') == 'page']
            except Exception:
                continue
            if not pages:
                continue
            cur = (pages[0].get('url') or '', pages[0].get('title') or '')
            last = cur
            if cur[0].startswith(('http://', 'https://')) and cur == seen:
                stable += 1
                if stable >= 4:  # same URL+title for ~4s: redirects have settled
                    break
            else:
                seen, stable = cur, 0
    finally:
        try:
            p.terminate()
            p.wait(timeout=8)
        except Exception:
            p.kill()
    return last


def check_account(ident):
    cfg = get_config()
    if not cfg['url']:
        raise MuseError('Chưa có link Muse để kiểm tra.')
    chrome = chrome_path()
    if not chrome:
        raise MuseError('Không tìm thấy Google Chrome.')
    with A.LOCK:
        a = _find(_accounts(), ident)
        if _alive(a.get('pid'), _profile(ident)):
            raise MuseError('Cửa sổ đăng nhập vẫn đang mở. Đăng nhập xong thì bấm “Xong, đóng cửa sổ”.')
    prof = _profile(ident)
    prof.mkdir(parents=True, exist_ok=True)
    final, title = _probe(chrome, prof, cfg['url'])
    cfg_host = re.sub(r'^www\.', '', re.sub(r'^https?://([^/]+).*$', r'\1', cfg['url']).lower())
    host = re.sub(r'^www\.', '', re.sub(r'^https?://([^/?#]+).*$', r'\1', final).lower())
    if not final.startswith('http'):
        status, detail = 'error', 'Không mở được trang Muse'
    elif LOGIN_HINT.search(final) or (cfg_host and host and not host.endswith(cfg_host.split(':')[0]) and not cfg_host.endswith(host)):
        status, detail = 'logged_out', f'Bị chuyển tới trang đăng nhập: {final[:120]}'
    else:
        status, detail = 'logged_in', (title or final)[:160]
    with A.LOCK:
        items = _accounts()
        a = _find(items, ident)
        a['status'], a['status_detail'], a['last_check'] = status, detail, time.time()
        _store(items)
        return _view(a)
