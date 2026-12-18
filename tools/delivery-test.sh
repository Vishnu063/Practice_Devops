#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
test ! -e .delivery
native/delivery start
if native/delivery verify; then exit 1; fi
git -C .delivery -c user.name=Operator -c user.email=operator@example.invalid revert --no-edit HEAD~1
native/delivery verify
native/delivery reset
native/delivery cleanup
