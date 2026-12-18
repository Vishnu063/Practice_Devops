# INC-137 · Wrong resolved address

The listener is correct. A simulated DNS record sends clients elsewhere. Correct the client record only. Run `./lab verify` to reproduce with a temporary loopback socket. Edit `.practice/service.json`. A nonzero result is expected before repair.

Use `./lab inspect` and `./lab verify` from the project root. Explain what the evidence rules out before your next step.
