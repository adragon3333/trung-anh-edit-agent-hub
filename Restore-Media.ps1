$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw 'Cai GitHub CLI, chay gh auth login, roi thu lai.' }
$assetDir = Join-Path $PSScriptRoot '.runtime/transfer'
New-Item -ItemType Directory -Path $assetDir -Force | Out-Null
& gh release download transfer-2026-11-30 --repo adragon3333/trung-anh-edit-agent-hub --pattern original-media.zip --dir $assetDir --clobber
if ($LASTEXITCODE -ne 0) { throw 'Tai media that bai. Kiem tra gh auth status va quyen truy cap repo private.' }
$hubPython = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $hubPython)) { throw 'Chay Setup-Windows.ps1 truoc.' }
& $hubPython scripts/restore-media.py (Join-Path $assetDir 'original-media.zip')
if ($LASTEXITCODE -ne 0) { throw 'Kiem tra media that bai.' }
