# MACRO Mars Cargo Rover

Control code for MACRO, an autonomous Mars cargo rover built by a team for Purdue's ENGR 161 (Project 3). The rover runs on a Raspberry Pi with a Raspberry Pi Build HAT driving LEGO motors and a Grove Base HAT reading the sensors.

## What the code does

`macro_rover_navigation.py` (originally `halloweentesting.py`) holds the rover's navigation and cargo logic:

- **Line following:** two line-finder sensors steer the rover by changing the speed of the left and right drive motors.
- **Magnet detection:** the IMU's magnetometer reads the magnetic field, sets a baseline on the first reading, and counts a magnetic marker on the track when the field rises well above that baseline, with a 3-second gap between detections.
- **Turns:** `execute_turn()` stops both drive motors and rotates one wheel 180 degrees to turn right or left.
- **Cargo delivery:** a third motor tilts the cargo platform down 90 degrees, waits, and brings it back up.
- **Safety stops:** the main loop stops the motors on a sensor read error or Ctrl+C.

Earlier test code for an ultrasonic wall stop, driving straight, and a button-driven platform is kept in the file as commented-out blocks.

## Hardware

| Port | Part |
| --- | --- |
| Build HAT A, B | Left and right drive motors |
| Build HAT D | Cargo platform motor |
| Base HAT D26, D18 | Left and right line finders |
| Base HAT D16 | Button |
| Base HAT I2C | IMU (magnetometer) |

## Running it

On the Raspberry Pi, with the `buildhat` and `basehat` Python libraries installed:

```
python3 macro_rover_navigation.py
```

Starting the Build HAT and motors takes about 10 seconds.

## Status

This is the code from testing, with its syntax and naming errors fixed. Its logic is unchanged.
