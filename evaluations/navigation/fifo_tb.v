// SPDX-License-Identifier: Apache-2.0
module bench;
 reg clk=0, reset=1, clear=0, valid=0, take=0;
 reg [32:0] data=0;
 wire ready, present;
 wire [32:0] result;
 wire [15:0] space, occupied;
 `DUT #(.WIDTH(33),.SIZE(6)) unit(
  .clk(clk),.reset(reset),.clear(clear),
  .i_tdata(data),.i_tvalid(valid),.i_tready(ready),
  .o_tdata(result),.o_tvalid(present),.o_tready(take),
  .space(space),.occupied(occupied));
 integer i, sent, got;
 task step;
 begin
   #2;
   if (!reset) begin
     if (valid && ready) sent=sent+1;
     if (present && take) begin
       $display("read %0d %0d",i,result);
       got=got+1;
     end
   end
   clk=1; #2; clk=0; #2;
   $display("after %0d %0d %0d %0d %0d %0d %0d",i,sent,got,ready,present,space,occupied);
 end
 endtask
 initial begin
   sent=0;got=0;i=0;step;reset=0;
   for(i=1;i<=148;i=i+1) begin
     valid=(i<=70)||(i==136)||(i==138)||(i==139)||(i==142);
     take=(i>=69)&&(i!=72)&&(i!=73)&&(i!=140);
     data=sent+1;
     step;
   end
   $finish;
 end
endmodule
