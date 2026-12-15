// SPDX-License-Identifier: Apache-2.0
module stretch;
  integer a,b,c,d,e,f,fd;
  reg clk=0, reset=1;
  wire [11:0] value;
  wire [9:0] interpolated;
  cic_interp #(.bw(10)) interp(clk,a[0],b[0],c[7:0],d[0],e[0],f[9:0],interpolated);
  wire ready, valid, last;
  wire [7:0] data;
  cic_decim #(.bw(12)) dsp(clk,a[0],b[0],c[7:0],d[0],e[0],f[11:0],value);
  axi_packet_gate #(.WIDTH(8),.SIZE(4),.USE_AS_BUFF(0))
    gate(clk,reset,a[0],c[7:0],d[0],e[0],b[0],ready,data,last,valid,f[0]);
  initial begin
    a=0;b=0;c=0;d=0;e=0;f=0;
    fd=$fopen("rows","r");
    repeat(2) begin #1;clk=1;#1;clk=0;end
    reset=0;
    while($fscanf(fd,"%d %d %d %d %d %d",a,b,c,d,e,f)==6) begin
      #1;
      if ($test$plusargs("rollback")) begin
        if (valid) $write("%0d %0d %0d ",ready,data,last);
        else $write("%0d -1 -1 ",ready);
      end
      clk=1; #1;
      if ($test$plusargs("rollback"))
        $display("%0d %0d",gate.wr_addr,gate.rd_addr);
      else if ($test$plusargs("interpolate")) $display("%0d %0d %0d",interpolated,interp.integrator[0],interp.pipeline[3]);
      else $display("%0d %0d %0d",value,dsp.sampler,dsp.pipeline[3]);
      clk=0;
    end
  end
endmodule
