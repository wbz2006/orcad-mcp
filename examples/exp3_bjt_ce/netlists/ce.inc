* Educational common-emitter circuit; simplified model, not a vendor device model.
.MODEL DEMO_NPN NPN (IS=1e-14 BF=70 VAF=100 CJE=8p CJC=4p TF=0.3n)
V_Vcc Vcc 0 DC 12
V_Vs Vs 0 DC 0 AC 1 SIN(0 5m 1k)
R_Rs Vs Vi 1k
C_C1 Vi B 10u
R_Rb1 Vcc B 57k
R_Rb2 B 0 30k
R_Rc Vcc C 2k
R_Re E 0 1k
C_Ce E 0 47u
C_C2 C Vo 10u
R_RL Vo 0 2k
Q_Q1 C B E DEMO_NPN
