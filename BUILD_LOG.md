# Build log

Plan: stdlib-only `main.py` writes one specific, sayable deadline excuse (1–140 characters, one sentence) to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output/entry.txt`, creating the output directory if needed and leaving the file mode 0644 without chmod-ing `/output`.

Local gate (run before commit):

- Command: `MAKEFUN_OUTPUT_DIR=/tmp/best-excuse-out python3 main.py`
- Exit code: 0
- Output: `I finished it at 11:57, then my toddler unplugged the router to charge his toy dinosaur, which apparently also needed the internet.`
- Character count: 131 (within 1–140, one sentence)
- SHA-256 of `entry.txt`: `02e7691839ecd7ad5ac82ab1a463f41f8f915401b670d101aae21d3ee0fe27a6`
- File mode: 0644
