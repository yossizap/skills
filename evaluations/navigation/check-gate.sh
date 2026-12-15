#!/bin/sh
set -eu
here=$(CDPATH='' cd "$(dirname "$0")" && pwd)
lib="$1/fpga/usrp3/lib"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
verilator --cc --exe -Wno-fatal --Mdir "$tmp" --top-module axi_packet_gate -GWIDTH=32 -GSIZE=3 -GUSE_AS_BUFF=0 -I"$lib/control" "$lib/fifo/axi_packet_gate.v" "$lib/fifo/axi_fifo.v" "$lib/fifo/axi_fifo_flop2.v" "$lib/control/ram_2port.v" "$here/gate.cpp"
make -s -j2 -C "$tmp" -f Vaxi_packet_gate.mk >&2
"$tmp/Vaxi_packet_gate"
