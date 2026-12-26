% 1. P — Default pidtune
[T_P_Default,L_P_Default,C_P_Default,info_P_Default] = ...
    analyzeClosedLoop(0.020587, 0, 0, 10, 1);

% 2. P — Target PM 53 deg
[T_P_PM53,L_P_PM53,C_P_PM53,info_P_PM53] = ...
    analyzeClosedLoop(0.023068, 0, 0, 10, 1);

% 3. PD — Default pidtune
[T_PD_Default,L_PD_Default,C_PD_Default,info_PD_Default] = ...
    analyzeClosedLoop(0.039315, 0, 0.11923, 10, 1);

% 4. PD — Target PM 53 deg
[T_PD_PM53,L_PD_PM53,C_PD_PM53,info_PD_PM53] = ...
    analyzeClosedLoop(0.049524, 0, 0.13936, 10, 1);

% 5. PI — Default pidtune
[T_PI_Default,L_PI_Default,C_PI_Default,info_PI_Default] = ...
    analyzeClosedLoop(0.010089, 0.0012438, 0, 10, 1);

% 6. PI — Target PM 53 deg
[T_PI_PM53,L_PI_PM53,C_PI_PM53,info_PI_PM53] = ...
    analyzeClosedLoop(0.0090533, 0.0014285, 0, 10, 1);

% 7. PI — overshoot 0
[T_PI_PM53,L_PI_PM53,C_PI_PM53,info_PI_PM53] = ...
    analyzeClosedLoop(0.0039, 6.9302e-04, 0, 10, 1);

% 8. PID — Default pidtune
[T_PID_Default,L_PID_Default,C_PID_Default,info_PID_Default] = ...
    analyzeClosedLoop(0.019524, 0.0023842, 0.039972, 10, 1);

% 9. PID with lead — Default pidtune + lead
[T_PIDClead_Default,L_PIDClead_Default,C_PIDClead_Default,info_PIDClead_Default] = ...
    analyzeClosedLoop(0.019524, 0.0023842, 0.039972, 10, 0.3);

% 10. PID — Target PM 53 deg
[T_PID_PM53,L_PID_PM53,C_PID_PM53,info_PID_PM53] = ...
    analyzeClosedLoop(0.019526, 0.0024879, 0.038311, 10, 1);

% 11. PID with lead — Target PM 53 deg + lead
[T_PIDClead_PM53,L_PIDClead_PM53,C_PIDClead_PM53,info_PIDClead_PM53] = ...
    analyzeClosedLoop(0.019526, 0.0024879, 0.038311, 10, 0.3);