# Anay Patel: project portfolio

Electrical and Computer Engineering, Purdue University, Class of 2030. Focus: embedded systems.

## Projects

### 1. Tether: autonomous drone with 360° obstacle detection

Embedded Systems @ Purdue · Sept 2026 to present · Flight subteam

- **Architecture:** ESP32-S3 sensor hub fuses six VL53L5CX 8×8 time-of-flight arrays (corners and sides) and a forward TF-Luna LiDAR, and sends obstacle data over MAVLink to a Lumenier LUX F765 flight controller.
- **Flight software:** ArduPilot runs entirely on the flight controller, so the drone stays flyable if the sensor-hub code fails.
- **Sensing:** the forward LiDAR's 2° beam handles long-range braking; the wide-field ToF arrays cover the sides.
- **Power and propulsion:** 4S 21700 Li-ion pack (Reliance RS50 cells), Tekko32 50A 4-in-1 ESC, EMAX ECO II 2207 motors, DeepSpace Seeker5 XL 5-inch frame.
- **My work:** selected the flight controller, ESC, motors and radio link; assembled the battery pack with copper-nickel busbars, insulation and inline protection; worked on sensor-to-flight-controller integration.
- **Status:** parts ordered Nov 2026; ArduPilot bring-up in progress.

### 2. MACRO: autonomous Mars cargo rover

ENGR 16100 · Fall 2026 · Worked on all subsystems in a team of four

Line-following rover that avoids obstacles, climbs a 30° incline and releases cargo at magnet-marked zones.

- **Hardware:** Raspberry Pi with Build HAT; two direct-drive motors on 81.6 mm wheels (differential drive); two line finders; ultrasonic sensor; IMU magnetometer; motor-driven release gate on a sloped cargo ramp.
- **Control software (Python):** two-sensor line following; obstacle stop at 10 cm with priority over all other behavior; magnetometer field-magnitude threshold with a 3 s debounce to count markers; calibrated speed control.
- **Modeling:** derived top speed, climbable incline, payload, obstacle height and turning radius from motor torque-speed curves, traction and center-of-gravity limits.
- **Results:** 70 cm/s measured top speed vs. 72 cm/s predicted; 20.7 cm/s in the 20 cm/s speed test; 1 m climb at 30° in 1.8 s empty and 2.9 s with 700 g.
- **Failure analysis:** line following and drop-off failed in the final demo because two-sensor logic couldn't track sharp turns and open-loop turns were tuned on carpet without cargo. Proposed fixes: gyro-based closed-loop turns, incline detection for speed control, a color sensor for center-line tracking.

### 3. Theseus 2 Mars mission, VAST at NASA Langley

Oct 2024 to July 2025 · Deputy Systems Manager

- Integrated five subsystem teams' designs into one in-situ Mars mission architecture.
- Six months of NASA systems engineering coursework; four papers on mission design architecture, focused on science and surface operations.

### 4. Engineering intern, Applied Impact Robotics

Sterling, VA · June to August 2025

- 3D CAD models and animations of mechanical parts for eight robotic systems (AutoCAD).
- Manufactured and soldered 12+ parts from those drawings to assembly tolerances.

### 5. Autonomous maze robot

STEP seminar · June 2025

- C++ obstacle detection and real-time path planning.
- Raspberry Pi coordinating multiple controllers between sensor inputs and motor outputs.

## Skills

- **Languages:** C, C++, Python, MATLAB, Java
- **Embedded:** ESP32-S3, Raspberry Pi, ToF and IR sensors, LiDAR, sensor drivers, ArduPilot, MAVLink, circuit prototyping, soldering, PCB design (learning)
- **Mechanical:** AutoCAD, Fusion 360 (Autodesk certified), Onshape, manufacturing
- **Tools:** Git

pate3318@purdue.edu · linkedin.com/in/anaypatel52
