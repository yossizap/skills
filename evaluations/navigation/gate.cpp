// SPDX-License-Identifier: Apache-2.0
#include "Vaxi_packet_gate.h"
#include <cstdio>
int main() {
  Vaxi_packet_gate gate;
  int accepted = 0;
  for (int t = 0; t <= 46; ++t) {
    const int n = accepted + 1;
    gate.clk = 0;
    gate.reset = t == 0;
    gate.clear = 0;
    gate.i_tvalid = t > 0 && n <= 25;
    gate.i_tdata = n;
    gate.i_tlast = n == 3 || n == 4 || n == 6 || n == 7 || n == 8 || n == 9 ||
                   n == 10 || n == 14 || n == 16 || n == 17 || n == 20 ||
                   n == 25;
    gate.i_terror = n == 2 || n == 6 || n == 16;
    gate.o_tready = (t >= 13 && t != 15 && t != 16 && t != 22 && t != 31);
    gate.eval();
    if (t != 0) {
      if (gate.i_tvalid && gate.i_tready) {
        std::printf("in %d %d\n", t, n);
        ++accepted;
      }
      if (gate.o_tvalid && gate.o_tready)
        std::printf("out %d %d %d\n", t, gate.o_tdata, gate.o_tlast);
      if (gate.o_tvalid && !gate.o_tready)
        std::printf("stall %d %d\n", t, gate.o_tdata);
    }
    gate.clk = 1;
    gate.eval();
  }
  gate.final();
}
