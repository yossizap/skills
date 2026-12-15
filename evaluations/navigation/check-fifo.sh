#!/bin/sh
set -eu
here=$(CDPATH='' cd "$(dirname "$0")" && pwd)
lib="$1/fpga/usrp3/lib"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for module in axi_fifo_legacy axi_fifo_bram; do
  case "$module" in
    axi_fifo_legacy) dir=fifo_200 ;;
    *) dir=fifo ;;
  esac
  iverilog -g2012 -I"$lib/control" -s bench -DDUT="$module" -o "$tmp/sim" "$here/fifo_tb.v" "$lib/$dir/$module.v" "$lib/control/ram_2port.v"
  echo "$module"
  vvp "$tmp/sim"
done
