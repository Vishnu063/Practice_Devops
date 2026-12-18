# INC-136 · Port drift

The client must use the service port without translation. Keep both addresses unchanged. Run `./lab verify` to reproduce with a temporary loopback socket. Edit `.practice/service.json`. A nonzero result is expected before repair.

Use `./lab inspect` and `./lab verify` from the project root. Explain what the evidence rules out before your next step.
