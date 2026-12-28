# MACRO: autonomous Mars cargo rover

ENGR 16100 · Fall 2026 · Worked on all subsystems in a team of four

Line-following rover that avoids obstacles, climbs a 30° incline and releases cargo at magnet-marked zones.

- **Hardware:** Raspberry Pi with Build HAT; two direct-drive motors on 81.6 mm wheels (differential drive); two line finders; ultrasonic sensor; IMU magnetometer; motor-driven release gate on a sloped cargo ramp.
- **Control software (Python):** two-sensor line following; obstacle stop at 10 cm with priority over all other behavior; magnetometer field-magnitude threshold with a 3 s debounce to count markers; calibrated speed control.
- **Modeling:** derived top speed, climbable incline, payload, obstacle height and turning radius from motor torque-speed curves, traction and center-of-gravity limits.
- **Results:** 70 cm/s measured top speed vs. 72 cm/s predicted; 20.7 cm/s in the 20 cm/s speed test; 1 m climb at 30° in 1.8 s empty and 2.9 s with 700 g.
- **Failure analysis:** line following and drop-off failed in the final demo because two-sensor logic couldn't track sharp turns and open-loop turns were tuned on carpet without cargo. Proposed fixes: gyro-based closed-loop turns, incline detection for speed control, a color sensor for center-line tracking.
- **Report and code:** [final report (PDF)](macro-rover/MACRO_Final_Report.pdf) · [report on GitHub](macro-rover/report/MACRO_Final_Report.md) · [navigation code](macro-rover/code/macro_rover_navigation.py)

[Back to portfolio](../README.md)
