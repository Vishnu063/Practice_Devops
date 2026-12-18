# INC-132 · Report command missing

The report helper works in an interactive shell with its directory on PATH. The scheduler only supplies /usr/bin:/bin. Repair the invocation. Edit `.practice/job.sh`. Verification runs your script as your user in a temporary working directory with a minimal environment. No system cron changes.

Use `./lab inspect` and `./lab verify` from the project root. Explain what the evidence rules out before your next step.
