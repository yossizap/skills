// SPDX-License-Identifier: Apache-2.0
module check;
  integer fd, a, b, c, d, e;
  reg clk = 0;
  reg clear = 1, valid = 0, lready = 0, rready = 0;
  reg [7:0] data = 0;
  wire [12:0] extended;
  sign_extend #(8,13) extender(data,extended);
  wire [10:0] sum;
  wire [5:0] rounded, residue;
  reg [5:0] sampled = 0;
  acc #(8,11) integrator(clk,clear,valid,data,sum);
  round #(11,6) narrow(sum,rounded,residue);
  always @(posedge clk) if (valid) sampled <= rounded;

  wire [8:0] results[2:8], errors[2:8];
  genvar n,mode;
  generate for (n=2;n<=8;n=n+1) begin: widths
    wire [n-1:0] y[0:7];
    wire [9-n:0] err[0:7];
    for (mode=0;mode<8;mode=mode+1) begin: modes
      round #(.bits_in(9),.bits_out(n),.round_to_nearest(mode[2]),
              .trunc(mode[1]),.round_to_zero(mode[0])) u(a[8:0],y[mode],err[mode]);
    end
    assign results[n]=y[{c[0],d[0],e[0]}];
    assign errors[n]=err[{c[0],d[0],e[0]}];
  end endgenerate

  wire lr,rr,lv,rv;
  wire [7:0] ld,rd;
  wire [1:0] ls,rs;
  wire accepted=valid && lr && rr;
  reg fan;
  initial fan=$test$plusargs("fork");
  axi_fifo_flop2 #(8) first(clk,1'b0,clear,data,fan?accepted:valid,lr,ld,lv,fan?lready:rr,ls,);
  axi_fifo_flop2 #(8) second(clk,1'b0,clear,fan?data:ld,fan?accepted:lv,rr,rd,rv,rready,rs,);
  integer p,q,r;
  initial begin
    fd=$fopen("rows","r");
    #1; clk=1; #1; clk=0;
    while ($fscanf(fd,"%d %d %d %d %d",a,b,c,d,e)==5) begin
      clear=a; valid=b; data=c; lready=d; rready=fan?e:d;
      #1;
      p=fan?accepted:lr;
      q=fan?(lv && lready ? {24'd0,ld}:32'hffffffff):(lv && rr);
      r=rv && rready ? {24'd0,rd} : 32'hffffffff;
      clk=1; #1;
      if (fan) $display("%0d %0d %0d %0d %0d",p,q,r,ls,rs);
      else if ($test$plusargs("tandem"))
        $display("%0d %0d %0d %0d %0d",p,q,r,4-ls-rs,rv?$signed({1'b0,rd}):-1);
      else if ($test$plusargs("integrate")) $display("%0d %0d %0d %0d",sum,rounded,residue,sampled);
      else if ($test$plusargs("extend")) $display("%0d",extended);
      else $display("%0d %0d",results[b],errors[b]);
      clk=0;
    end
  end
endmodule
