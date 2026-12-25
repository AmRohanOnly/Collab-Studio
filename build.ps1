param([Parameter(Mandatory)][string]$Runtime,[Parameter(Mandatory)][string]$Destination)
$ErrorActionPreference='Stop'
if(Test-Path $Destination){throw 'Choose a new output folder'}
$dir=(New-Item -ItemType Directory -Path $Destination).FullName
Copy-Item -LiteralPath $Runtime -Destination (Join-Path $dir 'runtime') -Recurse
foreach($f in 'VERSION','release.pub','studio.py','bridge.py','kernel.py','bootstrap.py','README.md','README.txt','Launcher.cs'){
 Copy-Item -LiteralPath (Join-Path $PSScriptRoot $f) -Destination $dir
}
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /target:winexe "/out:$dir\QwenStudio.exe" "$dir\Launcher.cs"
if($LASTEXITCODE){throw 'Launcher compilation failed'}
