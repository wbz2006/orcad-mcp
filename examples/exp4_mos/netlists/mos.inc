* Educational NMOS common-source circuit; simplified Level 1 model.
.MODEL DEMO_NMOS NMOS (LEVEL=1 VTO=0.7 KP=110u LAMBDA=0.04 CBD=5p CBS=2p)
M_M1 Drain Gate 0 0 DEMO_NMOS W=10u L=10u
V_Vdd Vdd 0 DC 5
R_Rd Vdd Drain 10k
V_Vin Gate 0 DC 2 AC 1
