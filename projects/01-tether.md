# Tether: autonomous drone with 360° obstacle detection

Embedded Systems @ Purdue · Sept 2026 to present · Flight subteam

- **Architecture:** an ESP32-S3 sensor hub reads every obstacle sensor and sends obstacle data over MAVLink to a Lumenier LUX F765 flight controller.
- **Flight software:** ArduPilot runs entirely on the flight controller, so the drone stays flyable if the sensor-hub code fails. The F765 is built for ArduPilot and breaks out I2C for the sensor hub.
- **Sensing:** single-zone ToF sensors facing front (narrow beam, 8 m range), up and down; multi-zone ToF arrays on the four corners; wide-beam ultrasonic sensors on the left, right and rear.
- **Power:** 4S1P pack of tabless 21700 Li-ion cells (Reliance RS50), chosen over LiPo for higher energy density and a safer failure mode in a crash, at the cost of lower peak current. Only a few cell models were viable once supply-chain-risk and out-of-stock parts were ruled out.
- **Propulsion:** Tekko32 50A 4-in-1 ESC, EMAX ECO II 2207 motors, DeepSpace Seeker5 XL 5-inch frame.
- **My work:** selected the flight controller, ESC, motors and radio link; assembled the battery pack with copper-nickel busbars, insulation and inline protection; worked on sensor-to-flight-controller integration.
- **Status:** frame, motors, flight controller, sensors and cells received by Nov 2026; ArduPilot bring-up in progress; sensors flashed.

**Current sensor layout**

![Tether sensor layout](tether/sensor-layout.png)

[Back to portfolio](../README.md)
