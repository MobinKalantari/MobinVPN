#!/bin/sh
# Starts the core. The data folder is the volume /var/lib/mobin-vpn.
# The first start opens the panel and the proxy to the network
# (mobin-vpn-core -setup-server) and prints the logins.
set -eu

data=/var/lib/mobin-vpn
mkdir -p "$data"
if [ ! -f "$data/config.json" ]; then
  mobin-vpn-core -data-dir "$data" -setup-server=-
fi
exec mobin-vpn-core -plain -data-dir "$data"
