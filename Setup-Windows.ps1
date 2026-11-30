param([switch]$WithWhisper, [switch]$WithBrowser)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$env:PYTHONUTF8 = '1'
if (-not (Get-Command node -ErrorAction SilentlyContinue)) { throw 'Can cai Node.js 22+ (khuyen nghi 24 LTS), roi mo lai PowerShell.' }
& node -e 'if(Number(process.versions.node.split(".")[0])<22) process.exit(1)'
if ($LASTEXITCODE -ne 0) { throw 'Can Node.js 22+.' }
if (-not (Test-Path -LiteralPath '.venv/Scripts/python.exe')) {
    if (Get-Command py -ErrorAction SilentlyContinue) { & py -3.12 -m venv .venv }
    elseif (Get-Command python -ErrorAction SilentlyContinue) { & python -m venv .venv }
    else { throw 'Can cai Python 3.12 roi chay lai.' }
    if ($LASTEXITCODE -ne 0) { throw 'Khong tao duoc .venv. Can Python 3.12.' }
}
$hubPython = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
& $hubPython -m pip --version 2>$null
if ($LASTEXITCODE -ne 0) { & $hubPython -m ensurepip --upgrade }
& $hubPython -m pip install -r requirements-lock.txt
if ($LASTEXITCODE -ne 0) { throw 'Cai Python dependencies that bai.' }
& npm.cmd install --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { throw 'Cai Node dependencies that bai.' }
if ($WithWhisper) {
    & $hubPython scripts/download-whisper.py
    if ($LASTEXITCODE -ne 0) { throw 'Tai Whisper that bai.' }
}
if ($WithBrowser) {
    & npx.cmd --yes '@puppeteer/browsers@2.10.5' install chrome-headless-shell@142.0.7444.175 --path .runtime/browser
    if ($LASTEXITCODE -ne 0) { throw 'Tai headless browser that bai.' }
}
& $hubPython scripts/doctor.py
if ($LASTEXITCODE -ne 0) { throw 'Kiem tra runtime that bai.' }
Write-Host 'San sang. Chay .\Start-Studio.cmd va mo http://localhost:4317 trong tab can dung.'
