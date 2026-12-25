$ErrorActionPreference='Stop'
$stage=Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $stage | Out-Null
$zip=Join-Path $stage 'python.zip'
$rt=Join-Path $stage 'runtime'
Invoke-WebRequest 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip' -OutFile $zip
if((Get-FileHash $zip).Hash -ne '4ACBED6DD1C744B0376E3B1CF57CE906F9DC9E95E68824584C8099A63025A3C3'){throw 'Runtime checksum mismatch'}
Expand-Archive -LiteralPath $zip -DestinationPath $rt
@('python312.zip','.','site-packages','..','import site') | Set-Content -Encoding ascii (Join-Path $rt 'python312._pth')
python -m pip install --target (Join-Path $rt 'site-packages') --platform win_amd64 --python-version 3.12 --only-binary=:all: --no-compile google-colab-cli==0.8.1 PySide6-Essentials==6.12.1
if($LASTEXITCODE){throw 'Package setup failed'}
$dest=Join-Path $PSScriptRoot 'QwenStudio'
& (Join-Path $PSScriptRoot 'build.ps1') -Runtime $rt -Destination $dest
& (Join-Path $dest 'runtime\python.exe') -B (Join-Path $PSScriptRoot 'smoke.py')
if($LASTEXITCODE){throw 'Smoke test failed'}
Compress-Archive -LiteralPath $dest -DestinationPath (Join-Path $PSScriptRoot 'QwenStudio-Windows.zip')
