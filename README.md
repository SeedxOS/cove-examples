# Welcome to Cove

Everything in this folder runs on your device, without an internet connection.
Open this folder in Cove (**File › Open Folder…**), then open a terminal with
**Terminal › New Terminal**. The terminal starts in this folder.

## Quick examples

```sh
python3 hello.py
node hello.js
node greet.ts
bash hello.sh
php hello.php
ruby hello.rb
lua hello.lua
node server.js
python3 server.py
```

`server.js` and `server.py` start a small web server. When it starts, Cove says which port it runs
on: tap **Open Preview** to see the page beside your code. While a server runs, its port is also in
the status bar at the bottom; tap it to open the page again.

Edit any file and run it again. Python files get completions, type checking and formatting from ty and Ruff.
JavaScript and TypeScript files get completions, Go to Definition and error checking.
`settings.yaml` shows YAML checking: break its indentation and an error appears.
Right-click in a file and choose **Format Document** to format it with Prettier.

`cove-python` shows Cove Python, the Python inside Cove: NumPy, pandas, Matplotlib, scikit-learn and more, and notebooks with tables and charts.
`cove-sdk` has short scripts that use your iPhone or iPad itself: notifications, photos, the calendar, location, widgets and Shortcuts.
`cove-sdk-packages` combines them with popular packages from pip and npm (installing those needs an internet connection).
`extensions` demonstrates built-in extensions ready out of the box: REST Client (`.http`), Excalidraw (`.excalidraw`), and Rainbow CSV (`.csv`).

## Learn a language

Each folder below is a complete course with lessons and exercises. You can check your answers
on your device. Open the folder's `README.md` to start.

| Folder | What you learn | How you check |
| --- | --- | --- |
| `python-tour` | Python, from `print` to classes, testing and `asyncio` (about 160 lessons) | `python3 runner/runner.py <lesson>` |
| `javascript-javascripting` | JavaScript basics (20 lessons) | `node bin/javascripting verify answer.js` |
| `nodejs-learnyounode` | Node.js: files, streams, HTTP servers (13 lessons) | `node bin/learnyounode verify answer.js` |
| `typescript-type-challenges` | TypeScript types (190 puzzles) | The red errors in the editor disappear |
| `bash-exercises` | Bash scripting (96 exercises) | `bash check.sh <exercise>` |
| `php-koans` | PHP (26 topics, 183 checks) | `php -n path_to_enlightenment.php` |
| `sql-murder-mystery` | SQL, by solving a murder case | `python3 check.py` |
| `git-katas` | Git (36 practice scenarios) | Follow each kata's steps |
| `command-line-murders` | Command-line tools such as `grep`, by solving a case | `bash check.sh` |

Each course keeps its original license and credits in its own folder.
