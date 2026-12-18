#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
exec ./lab cleanup 028
