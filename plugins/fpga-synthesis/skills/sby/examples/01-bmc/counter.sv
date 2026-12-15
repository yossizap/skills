module counter(input wire clk);
  reg [2:0] q = 0;
  always @(posedge clk) q <= q + 1'b1;
  always @(posedge clk) begin
`ifdef POSITIVE
    assert(q <= 3'd7);
`else
    assert(q != 3'd5);
`endif
  end
endmodule
