#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
exec ./lab verify 142
