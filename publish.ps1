param([Parameter(Mandatory)][string]$Runtime)
$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
$python=Join-Path (Resolve-Path $Runtime) 'python.exe'
$v=(Get-Content VERSION -Raw).Trim()
if($v -notmatch '^\d+\.\d+\.\d+$'){throw 'Invalid VERSION'}
if(git status --porcelain){throw 'Commit changes before publishing'}
git fetch origin main
if($LASTEXITCODE -or (git rev-parse HEAD) -ne (git rev-parse origin/main)){throw 'Push main first'}
& $python -B smoke.py
if($LASTEXITCODE){throw 'App tests failed'}
& $python -B test_updates.py
if($LASTEXITCODE){throw 'Update tests failed'}
& $python -B sign.py updates/studio.qsu
if($LASTEXITCODE){throw 'Signing failed'}
& $python -B test_updates.py updates/studio.qsu
if($LASTEXITCODE){throw 'Verification failed'}
git add updates/studio.qsu
git commit -m "Publish signed desktop update v$v"
if($LASTEXITCODE){throw 'Release commit failed'}
git push origin HEAD:main
if($LASTEXITCODE){throw 'Push failed'}
