# Qwen Studio Desktop

Windows coding assistant with a local Qt interface and a Google Colab backend. See README.txt for setup and limitations. The Windows Colab CLI integration is experimental.

## Windows download

[Get the Windows x64 build](https://github.com/AmRohanOnly/Collab-Studio/releases/download/v1.2.0/QwenStudio-Windows.zip)

To build locally on Windows x64 with Python, pip, PowerShell and the .NET Framework compiler installed, run `./make-portable.ps1` from a fresh checkout.

## Running the app

Extract the Windows ZIP and open QwenStudio.exe. Keep the runtime folder beside the executable. Updates download directly from [AmRohanOnly/Collab-Studio](https://github.com/AmRohanOnly/Collab-Studio) without a GitHub login. Google sign-in is required for Colab.

## Agent workflow

Choose **Website · build and verify** or ask Run Agent to build a website in Auto mode. Open an empty folder or a small standalone index.html project. One approval enables automatic saving, Vite setup, npm install, an in-memory production build and real Chrome or Edge checks at 1366px and 390px. Studio tries up to three Qwen repairs and checks each result again. Use Live preview to open the passing page. End preview shuts down the server.

Website mode targets self-contained pages up to 15,000 characters. It shares index.html and abbreviated check errors with Colab. Screenshots stay under %LOCALAPPDATA%/QwenStudioDesktop/checks. The browser probe blocks external HTTP requests and exercises selected controls. It cannot judge aesthetics or verify every behavior. The preview opened in your own browser has normal network access. Only use trusted projects. Undo covers source edits, excluding generated npm lockfiles and installed modules. Choose General coding for frameworks, custom Vite configuration, multi-file projects, attachments and custom tests.

Open a trusted project and enable **Auto-install dependencies** to install root package.json and requirements.txt dependencies before a run and after manifest changes. Studio uses a checksum-pinned private Node runtime for npm and a per-project virtual environment for Python. Python dependencies require a local Python installation with venv. Automatic installation disables npm lifecycle scripts and uses binary Python packages. Inspect project manifests before enabling it.

**Terminal** works independently of Colab. Enter PowerShell commands in the project folder. The shell keeps its own working directory. Choose End shell to stop it. Each model-proposed command runs in a new PowerShell process at the project root after confirmation. You choose whether to share output excerpts. Commands are not sandboxed. Back up your work first.

**Live preview** opens the site in your default browser. Static projects need an index.html in the root. The loopback server reloads the page when loaded assets change. Projects with an npm dev script require approval and support for host and port options, such as Vite or Next.js. Use End preview to shut it down. You can preview manually without connecting a GPU.

The agent pages through project files and can read and patch excerpts of larger files. No fixed step or file count ends a run. Model context and output length, Colab quotas and memory still apply. Repeated identical actions prompt for confirmation. Stop ends the current run and Release GPU frees the remote runtime. Undo restores direct agent edits only. It cannot reverse commands, tests, dependency installation or other side effects.

## Updates

The launcher checks the signed updates/studio.qsu on the main branch on startup and every six hours. Check for updates runs the same check immediately. An offline check leaves the current version running. A signed update activates when the app next starts. Signing uses Ed25519. The public key ships with the launcher, and the release credential stays in the publisher's Windows Credential Manager. Never commit private keys or user data.

The app keeps chat state and CLI files in %LOCALAPPDATA%\QwenStudioDesktop, separate from executable files. The backups directory keeps five recent plaintext chat snapshots. To recover manually, exit the app, copy desktop.json somewhere safe, then copy the desired snapshot to desktop.json. The updates directory contains verified versions and failure markers. A failed startup falls back to a prior build. To return to the installed base, close the app and rename the updates folder while offline. User projects require their own backups. Unsaved drafts and in-memory undo history do not persist across app exits.

## Publishing a feature

1. Edit studio.py, bridge.py or kernel.py. Keep compatibility with the shipped runtime and profile schema.
2. Increase VERSION (three integers), commit and push to main.
3. Run ./publish.ps1 -Runtime C:\path\to\QwenStudio\runtime from the repository on the original signing PC. It runs tests, signs and pushes the update package. Ordinary source changes do not ship automatically.
4. Download the asset and verify using runtime\python.exe -B test_updates.py updates/studio.qsu.

Launcher, bootstrap, dependency, schema and signing key changes require a new portable build and manual distribution. For a rebuild, use build.ps1 with a previously verified portable runtime. The original runtime uses CPython 3.12.10 Windows x64 embedded, PySide6 Essentials, google-colab-cli 0.8.1 and dependencies in runtime/site-packages. python312._pth includes python312.zip, dot, site-packages, parent directory and import site. The runtime is excluded from source control.
