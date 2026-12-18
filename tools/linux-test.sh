#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
test ! -e .linux
trap 'native/linux cleanup' EXIT
for i in {1..10}; do
 native/linux start "$i"
 if native/linux verify; then exit 1; fi
 case $i in
 1) echo 0.2 > .linux/poll;;
 2) echo 12 > .linux/batch;;
 3) rm .linux/.cache/objects;;
 4) kill -HUP "$(cat .linux/pid)"; sleep .3;;
 5) echo 127.0.0.2 > .linux/bind; native/linux restart;;
 6) chmod 600 .linux/authorized_keys;;
 7) echo bill > .linux/WorkingDirectory;;
 8) echo 0.01 > .linux/delay;;
 9) find .linux/tmp -type f -delete;;
 10) echo 300 > .linux/soft;;
 esac
 native/linux verify
 native/linux cleanup
done
trap - EXIT
