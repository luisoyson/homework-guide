* Problem 1: common-source amplifier with resistive load
.param VDD=1.8 RD=10k
VDD vdd 0 {VDD}
VIN in 0 DC 0.6 AC 1
RD vdd out {RD}
M1 out in 0 0 nch W=2u L=0.18u
.model nch nmos (level=1 vto=0.4 kp=200u lambda=0)
.op
.ac dec 20 1 1G
.end
