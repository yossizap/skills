// SPDX-License-Identifier: Apache-2.0
// Bounded accepted-edge trace for the pinned axi_packet_gate fixture.
module gate_trace;
  reg clk = 0;
  always #5 clk = ~clk;
  reg reset = 1;
  reg clear = 0;
  reg [7:0] i_tdata = 0;
  reg i_tlast = 0;
  reg i_terror = 0;
  reg i_tvalid = 0;
  wire i_tready;
  wire [7:0] o_tdata;
  wire o_tlast;
  wire o_tvalid;
  reg o_tready = 1;

  axi_packet_gate #(.WIDTH(8), .SIZE(4)) dut (
    .clk(clk), .reset(reset), .clear(clear),
    .i_tdata(i_tdata), .i_tlast(i_tlast), .i_terror(i_terror),
    .i_tvalid(i_tvalid), .i_tready(i_tready),
    .o_tdata(o_tdata), .o_tlast(o_tlast), .o_tvalid(o_tvalid),
    .o_tready(o_tready)
  );

  integer edge_id;
  integer pre_addr;
  integer pre_head;
  integer enqueue;
  integer enqueue_addr;

  initial begin
    repeat (3) @(negedge clk);
    reset = 0;
    for (edge_id = 1; edge_id <= 7; edge_id = edge_id + 1) begin
      @(negedge clk);
      i_tvalid = 1;
      i_tdata = edge_id;
      i_tlast = (edge_id == 3 || edge_id == 6 || edge_id == 7);
      i_terror = (edge_id == 2 || edge_id == 6);
      #1;
      if (i_tready !== 1'b1) $fatal(1, "input backpressure or unknown before E%0d", edge_id);
      @(posedge clk);
      if (dut.wr_en !== 1'b1) $fatal(1, "input not accepted at E%0d", edge_id);
      pre_addr = dut.wr_addr;
      pre_head = dut.wr_head_addr;
      enqueue = dut.afifo_i_tvalid && dut.afifo_i_tready;
      enqueue_addr = dut.afifo_i_tdata;
      #1;
      $display("E%0d data=%0d last=%0d error=%0d pre_addr=%0d pre_head=%0d enqueue=%0d enqueue_addr=%0d post_addr=%0d post_head=%0d",
               edge_id, edge_id, i_tlast, i_terror, pre_addr, pre_head,
               enqueue, enqueue_addr, dut.wr_addr, dut.wr_head_addr);
    end
    @(negedge clk);
    i_tvalid = 0;
    $finish;
  end
endmodule
