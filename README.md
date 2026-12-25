# Qwen Studio Desktop

Windows coding assistant with a local Qt interface and a Google Colab backend. See README.txt for setup and limitations. The Windows Colab CLI integration is experimental.

## Windows download

[Get the Windows x64 build](https://github.com/AmRohanOnly/Collab-Studio/releases/download/v1.0.1/QwenStudio-Windows.zip)

To build locally on Windows x64 with Python, pip, PowerShell and the .NET Framework compiler installed, run `./make-portable.ps1` from a fresh checkout.

## Running the app

Extract the Windows ZIP and open QwenStudio.exe. Keep the runtime folder beside the executable. Updates download directly from [AmRohanOnly/Collab-Studio](https://github.com/AmRohanOnly/Collab-Studio) without a GitHub login. Google sign-in is required for Colab.

## Updates

The launcher checks the signed updates/studio.qsu on the main branch on startup and every six hours. Check for updates runs the same check immediately. An offline check leaves the current version running. A signed update activates when the app next starts. Signing uses Ed25519. The public key ships with the launcher, and the release credential stays in the publisher's Windows Credential Manager. Never commit private keys or user data.

The app keeps chat state and CLI files in %LOCALAPPDATA%\QwenStudioDesktop, separate from executable files. The backups directory keeps five recent plaintext chat snapshots. To recover manually, exit the app, copy desktop.json somewhere safe, then copy the desired snapshot to desktop.json. The updates directory contains verified versions and failure markers. A failed startup falls back to a prior build. To return to the installed base, close the app and rename the updates folder while offline. User projects require their own backups. Unsaved drafts and in-memory undo history do not persist across app exits.

## Publishing a feature

1. Edit studio.py, bridge.py or kernel.py. Keep compatibility with the shipped runtime and profile schema.
2. Increase VERSION (three integers), commit and push to main.
3. Run ./publish.ps1 -Runtime C:\path\to\QwenStudio\runtime from the repository on the original signing PC. It runs tests, signs and pushes the update package. Ordinary source changes do not ship automatically.
4. Download the asset and verify using runtime\python.exe -B test_updates.py updates/studio.qsu.

Launcher, bootstrap, dependency, schema and signing key changes require a new portable build and manual distribution. For a rebuild, use build.ps1 with a previously verified portable runtime. The original runtime uses CPython 3.12.10 Windows x64 embedded, PySide6 Essentials, google-colab-cli 0.8.1 and dependencies in runtime/site-packages. python312._pth includes python312.zip, dot, site-packages, parent directory and import site. The runtime is excluded from source control.
