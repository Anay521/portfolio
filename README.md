# Anay Patel: project portfolio

I’m a first-year Electrical and Computer Engineering student in Purdue’s John Martinson Honors College, focused on embedded systems. The four projects below cover sensor integration and firmware on a drone, autonomous control code on a rover, systems engineering across a large team, and drawing and building real parts in a robotics shop.

## Projects

### 1. Tether: autonomous drone with 360° obstacle detection

Embedded Systems @ Purdue · Sept 2026 to present · Electrical and computer engineer, Flight Platform subteam

Tether is a club drone that detects obstacles in every direction and hands that data to the flight controller, so the off-the-shelf flight software keeps the drone flying even if our own code fails.

- **Architecture:** an ESP32-S3 sensor hub reads six VL53L5CX 8×8 time-of-flight arrays (corners and sides) and a Benewake TF-Luna LiDAR (forward), then reports obstacles to a Lumenier LUX F765 flight controller running ArduPilot over MAVLink.
- **Flight platform:** DeepSpace Seeker5 XL 5-inch frame, EMAX ECO II 2207 motors, Holybro Tekko32 50A 4-in-1 ESC, and a 4S pack built from Reliance RS50 21700 cells.
- **My part:** on the Flight subteam, I helped choose the flight controller, ESC, motors and radio link, and I worked with the other engineers on integrating the perception system with the flight controller. I raised integration questions, such as whether the forward LiDAR’s 2° field of view was enough for obstacle detection and whether the sensor hub would talk to the flight controller over MAVLink.
- **Battery pack:** I assembled the drone’s custom 21700 Li-ion pack, with copper-nickel busbars, insulation and inline protection.
- **Status:** parts were ordered in November 2026, and ArduPilot setup on the flight controller is under way.

### 2. MACRO: autonomous Mars cargo rover

ENGR 16100 Project 3 · Fall 2026 · Team of four (Elise Hess, Anay Patel, Ethan Pippin, Simar Puri)

We designed, built and coded a rover for a simulated L3Harris request for proposal: follow a lined course on its own, avoid obstacles, climb a 30° hill and drop three kinds of cargo upright at magnet-marked delivery zones.

- **My part:** I worked across all of the rover’s subsystems with my three teammates: chassis and drive, the cargo ramp and release gate, sensor mounting, the navigation code and the physics analysis.
- **Hardware:** Raspberry Pi with Build HAT, two direct-drive motors, two line-finder sensors, an ultrasonic sensor that stops the rover at 10 cm, an IMU magnetometer that detects floor magnets, and a motor-driven gate on a sloped cargo ramp.
- **Software:** Python control loop with line following, magnet counting with a 3-second debounce, obstacle stops that override everything else, and a calibrated speed controller. I can share the navigation code (line following, magnet detection and cargo gate control) on request.
- **Analysis:** we derived top speed, climbable incline, payload, obstacle height and turning radius from motor torque-speed curves, traction and center-of-gravity limits, and scaled the design to Earth and Mars versions.
- **Results:** measured top speed of 70 cm/s, 97% of the 72 cm/s we predicted. In the graded speed test the rover covered 200 cm in 9.66 s (20.7 cm/s against a 20 cm/s target). It passed 3 of 4 tasks at the second proof of concept.
- **What failed and why:** in the final demo, line following and the magnet drop-off failed. Our report traces this to two-sensor logic that couldn’t handle sharp turns and to turns hardcoded on carpet without cargo, and proposes gyro-based turns, incline detection and a color sensor as fixes.

### 3. Theseus 2 Mars mission plan, VAST at NASA Langley

Virginia Aerospace Science and Technology Scholars · Oct 2024 to July 2025 · Deputy Systems Manager (Summer Academy)

- **Role:** Deputy Systems Manager for a 16-person mission team, coordinating five subteams into one in-situ mission plan for exploring and researching Mars.
- **Work:** six months of NASA systems engineering coursework and four research papers on mission design architecture, focused on Science and Surface Operations.
- **Result:** presented the integrated mission design to a board of NASA scientists and took their questions.

### 4. Engineering intern, Applied Impact Robotics

Sterling, VA · June to August 2025

- **CAD:** designed 3D CAD models and animations of mechanical parts for eight robotic systems in AutoCAD.
- **Fabrication:** manufactured and soldered more than 12 parts from those drawings with shop tools, holding the dimensional accuracy needed for final assembly.

### Also

- **Autonomous maze robot (June 2025):** programmed obstacle detection and real-time path planning in C++, with a Raspberry Pi coordinating several controllers between sensors and motors.
- **ES@P Director of Outreach (Sept 2026 to present):** I contacted about a dozen engineering companies about sponsoring club projects and recruiting events, and two of them agreed to calls in January 2027. I also standardized the club’s project attendance records so it can track member and event outcomes.

## Skills

- **Languages:** C, C++, Python, MATLAB, Java
- **Embedded and electronics:** ESP32-S3, Raspberry Pi, IR and time-of-flight sensors, sensor driver integration, circuit design and prototyping, soldering, ArduPilot and MAVLink (learning); started learning PCB design in fall 2026
- **Design tools:** AutoCAD, Fusion 360 (Autodesk certified), Onshape, Git
- **Systems:** systems engineering, autonomous navigation, requirements and specification reviews, work breakdown structures, functional block diagrams, technical presentations
- **Coursework:** C and MATLAB, Engineering Design, Multivariate Calculus, Linear Algebra, Python for Data Science

Anay Patel · pate3318@purdue.edu · linkedin.com/in/anaypatel52
