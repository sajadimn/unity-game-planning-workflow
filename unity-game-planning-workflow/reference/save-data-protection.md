# Save data protection (all projects)

Never change the user's save data, in any project.

1. Before any play-mode run, PlayMode test or other run that boots the game, stop and back up the save data into the scratchpad:
   - `defaults export "unity.<company>.<product>" <scratchpad>/prefs.plist` (PlayerPrefs / EncryptedPlayerPrefs live in this macOS preferences domain; company and product come from `ProjectSettings/ProjectSettings.asset`).
   - Copy `~/Library/Application Support/<company>/<product>` (underscores replace `:` in the folder name).
2. Run the test.
3. Stop play mode, wait a few seconds, then restore **from inside the running Editor**: `PlayerPrefs.DeleteAll()`, set every key of the backup with its type (int / float / string) and `PlayerPrefs.Save()` (e.g. `unity command script eval_file` reading a key list made from the backup plist; keep that file in the scratchpad). `defaults import` alone is not enough while Unity is open: the Editor keeps the changed prefs in memory, the next play run reads them and writes them back to disk, so the file looks restored but the game is not.
4. Check: export again and compare with the backup (the difference must be empty), and once in play mode read a changed value (e.g. coins) to confirm the game sees the backup. Only Unity analytics files in Application Support may differ.
5. Keep the first backup of the session: never overwrite it with a later export, which may already hold changed values.
6. EditMode tests that only open scenes do not touch saves and need no backup.
7. Never print or edit the save keys (`EncryptedPlayerPrefsKeys.asset`).
