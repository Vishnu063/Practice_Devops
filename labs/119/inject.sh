#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
exec ./lab inject 119
