# Unity tools

## Unity MCP
- Use the Unity MCP tools when the session has them: refresh, compile, console, scenes, tests.
- If the session's MCP connection failed but Unity is open, check the server (`http://127.0.0.1:8080/mcp`). If it answers, drive it with this skill's scripts:
  - `python3 -I scripts/unity_mcp.py list` shows the tools; `python3 -I scripts/unity_mcp.py <tool> '<json args>'` calls one.
  - `scripts/unity_run_tests.sh '{"mode":"EditMode"}'` starts a test job and polls it; `group_names` takes a regex such as `FT06_(19|20)`.
- After a refresh, wait about 25 s before reading the console.

## Unity CLI
- `unity status` (state "ready"), `unity command console status` (compile state), `unity command test list|run --mode EditMode --filter …`.
- PlayMode: `unity command test run --mode PlayMode --async_tests`, then poll `unity command test status`.
- Editor `delayCall` / `InitializeOnLoad` work waits until Unity updates; `unity command editor focus` makes it run.
- Unity runs tests several times slower in the background; a heavy `[Slow]` test may need a timing-only `[Timeout]` (say so in the PR).
- Headless, with the Editor closed: `Unity -batchmode -projectPath . -runTests -testPlatform EditMode -testCategory '!Slow'`.

## Screenshots (visual checks)
1. Back up the save data (`save-data-protection.md`).
2. `unity command editor.playmode start`, then `unity command editor focus` (the Game view only redraws in front).
3. Switch language with `script eval` (`LocalizeSetting.SetLocalizationSetting`).
4. `script eval` `ScreenCapture.CaptureScreenshot("Temp/x.png", 3)` for a sharp image. (`capture game_view --save_path` writes into `Assets/`: move the file out and delete it.)
5. Stop play mode, restore the save data and `ProjectSettings/EditorSettings.asset`.

## No tools at all
Tell the user exactly what to click (for example Window → General → Test Runner → EditMode → Run Selected) and wait for the result.

## Notes
- Editor scripts: use `System.IO.Path` (a game may have its own `Path` class).
- macOS `tar` adds `._*` files: build package tarballs with `COPYFILE_DISABLE=1 tar --no-xattrs`.
