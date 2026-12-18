# INC-135 · Listener inaccessible

The API must listen on 127.0.0.1. The client endpoint is fixed. Repair only the listener. Run `./lab verify` to reproduce with a temporary loopback socket. Edit `.practice/service.json`. A nonzero result is expected before repair.

Use `./lab inspect` and `./lab verify` from the project root. Explain what the evidence rules out before your next step.
