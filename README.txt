QWEN STUDIO DESKTOP  |  Windows x64 preview
Keep this folder together. Extract the ZIP before starting QwenStudio.exe.
No VS Code, Python installation or separate notebook is required.

1. Click Sign in with Google. Approve the official Colab CLI in your browser.
   Paste the one-time code from Google into the desktop prompt. Do not share it.
2. Choose T4 and Start Qwen. Confirm only if you accept Colab usage costs.
   If resuming a previous session, click Check connection. The session name is qwenstudio.
3. Qwen loads automatically. Wait for Ready. Initial download is about 8 GB.
4. Ask a question or open a trusted project and choose Run agent.
Choose **Website · build and verify** or ask Run Agent to build a website in Auto mode. Open an empty folder or a small standalone index.html project. One approval enables automatic saving, Vite setup, npm install, an in-memory production build and real Chrome or Edge checks at 1366px and 390px. Studio tries up to three Qwen repairs and checks each result again. Use Live preview to open the passing page. End preview shuts down the server.

Website mode targets self-contained pages up to 15,000 characters. It shares index.html and abbreviated check errors with Colab. Screenshots stay under %LOCALAPPDATA%/QwenStudioDesktop/checks. The browser probe blocks external HTTP requests and exercises selected controls. It cannot judge aesthetics or verify every behavior. The preview opened in your own browser has normal network access. Only use trusted projects. Undo covers source edits, excluding generated npm lockfiles and installed modules. Choose General coding for frameworks, custom Vite configuration, multi-file projects, attachments and custom tests.

5. Release GPU before quitting. Stopping a task does not release a runtime.
   Check Google Colab's Manage sessions if the app crashes or a request times out.
   Sign out clears shared CLI credentials on this PC. It does not stop the GPU.

The bundled Google Colab CLI 0.8.1 is experimental on Windows.
Google officially supports Linux and macOS. GPU access depends on your account,
quota and availability. The CLI may not have the same access as browser Colab.
See https://github.com/googlecolab/google-colab-cli
See https://research.google.com/colaboratory/faq.html

Only open trusted folders. Commit or back up changes first. Chat history and
CLI state are local under %LOCALAPPDATA%\QwenStudioDesktop. Chats are plaintext.
Google's CLI uses your system keyring. The Activity tab shows task errors.
Ask sends recent messages and attachments. Agent sends ranked source files,
paths and approved failure output to Google Colab. Filters can miss secrets.
Agent reads files in pages without a fixed step or file count. Use Stop to end a run.
Terminal opens a project PowerShell session. Agent commands require approval.
Auto-install uses npm and Python requirements.txt. See README.md for details.
Live preview opens the site locally in your browser. End preview stops the server.
Undo cannot reverse commands or installed packages.
Review is the default. Undo applies to the last run during this session only.
Test commands use the tools installed on your PC and run with your permissions.
Undo cannot reverse test side effects. Closing the app loses undo history.

This personal preview includes Python 3.12, Qt for Python (PySide6 Essentials),
Google Colab CLI and dependencies. See runtime for licenses and package metadata.
Qt for Python source and license information https://www.qt.io/qt-for-python
Model information https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
Official model https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
