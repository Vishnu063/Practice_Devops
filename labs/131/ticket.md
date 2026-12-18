# INC-131 · Invoice export missing

A scheduled export works in its own directory and fails elsewhere. Keep invoices beside the script. Reproduce from another directory. Edit `.practice/job.sh`. Verification runs your script as your user in a temporary working directory with a minimal environment. No system cron changes.

Use `./lab inspect` and `./lab verify` from the project root. Explain what the evidence rules out before your next step.
