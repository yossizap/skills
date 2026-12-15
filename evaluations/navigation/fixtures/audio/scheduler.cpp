// SPDX-License-Identifier: Apache-2.0
#include <array>
#include <cstdint>
struct State {
  int previous = 0;
};
using Frame = std::array<int16_t, 160>;
int analyze(State &state, const Frame &frame) {
  int peak = 0;
  for (int sample : frame) {
    int delta = sample - state.previous;
    if (delta > peak)
      peak = delta;
    state.previous = sample;
  }
  return peak;
}
// Called once per block for the same 16 streams, in stable index order.
std::array<int, 16> batch(const std::array<Frame, 16> &inputs) {
  static State scratch;
  std::array<int, 16> output;
  for (int i = 0; i < 16; ++i)
    output[i] = analyze(scratch, inputs[i]);
  return output;
}
