#halloweentesting.py
from basehat import UltrasonicSensor, LineFinder, Button
from buildhat import Motor
from basehat import HallSensor
from basehat import IMUSensor
import time
import math
motorL = Motor('A')
motorR = Motor('B')
motorP = Motor('D')

def main():
    print("Initiating BuildHAT and motors")
    print("this may take a while (~10 seconds)")



    button = Button(16)
    left_sensor = LineFinder(26)
    right_sensor = LineFinder(18)
    IMU = IMUSensor()
    bx, by, bz = IMU.getMag()
    firstRef = True
    ref = 0
    magnet_count = 0
    last_detect_time = 0

    def line_following():
        left_val = left_sensor.value
        right_val = right_sensor.value


        if left_val == 1 and right_val == 0:
            print("Veering left")
            motorL.start(-3)
            motorR.start(20)
        elif right_val == 1 and left_val == 0:
            print("Veering right")
            motorL.start(-20)
            motorR.start(3)
        else:
            print("Going straight")
            motorL.start(-20)
            motorR.start(20)

        #time.sleep(0.4)

    def execute_turn(direction):
        #stop driving straight
        motorL.stop()
        motorR.stop()
        if direction == "right":
            motorL.run_for_degrees(-180, blocking=True)
        elif direction == "left":
            motorR.run_for_degrees(180, blocking=True)

    def navigate_track():
        nonlocal firstRef, ref, magnet_count, last_detect_time
        x, y, z = IMU.getMag()
        m = math.sqrt(x**2 + y**2 + z**2)
        for i in range(5):

            if firstRef:
                ref = m
                firstRef = False
                return

            if m > ref + 150 and (time.time() - last_detect_time > 3.0):
                last_detect_time = time.time()
                magnet_count += 1
                print(f"Magnet {magnet_count} detected!")

            if magnet_count == 1 or magnet_count == 3:
                execute_turn("right")
            elif magnet_count == 2:
                motorP.run_for_degrees(-90, blocking=True)
                time.sleep(1.0)
                motorP.run_for_degrees(90, blocking=True)

    def full_run():
        nonlocal firstRef, ref, magnet_count, last_detect_time

        for i in range(3):
            count = 0
            x, y, z = IMU.getMag()
            m = math.sqrt(x**2 + y**2 + z**2)
            line_following()
            if firstRef:
                ref = m
                firstRef = False


            if m > ref + 150 and (time.time() - last_detect_time > 3.0):
                last_detect_time = time.time()
                count = count + 1
                #magnet_count += 1
                print(f"Magnet {magnet_count} detected!")
                if count == 1:
                    execute_turn("right")

                elif count == 2:
                    motorP.run_for_degrees(-90, blocking=True)
                    time.sleep(1.0)
                    motorP.run_for_degrees(90, blocking=True)






    def test_IMU():
       nonlocal firstRef, ref
       line_following()
       x, y, z = IMU.getMag()
       m = math.sqrt(x**2 + y**2 + z**2)
       print(" MX = %7.2f uT  MY = %7.2f uT  MZ = %7.2f uT  mag = %7.2f" % (x, y, z, m))
       if firstRef == True:
           ref = m
           firstRef = False
       if firstRef == False and m > ref + 150:
           print("Magnet detected")
           time.sleep(3.0)
           motorP.run_for_degrees(-90)

    def test_IMU_t():
       nonlocal firstRef, ref
       has_turned = False
       line_following()
       x, y, z = IMU.getMag()
       m = math.sqrt(x**2 + y**2 + z**2)
       print(" MX = %7.2f uT  MY = %7.2f uT  MZ = %7.2f uT  mag = %7.2f" % (x, y, z, m))
       if firstRef == True:
           ref = m
           firstRef = False
       if firstRef == False and m > 90 and not has_turned:
           print("Magnet detected")
           has_turned = True
           #time.sleep(3.0)
           motorR.stop()
           motorL.stop()
           motorL.run_for_degrees(-180, blocking = False)

           line_following()

    try:
        while True:
            try:
                #motorL.stop()
                #motorR.stop()
                line_following()
                #drop()
                #test_IMU()
                #test_IMU_t()
                '''
                # US WALL STOP
                value = ultra.getDist # get the distance to wall

                print(f"Sensor: {value} Motor A: {motorL.get_position()}  B: {motorR.get_position()} ")

                if(value != None and value < 10): # if about to hit wall, stop wheels
                    print("Stopped")
                    motorL.stop()
                    motorR.stop()
                else:
                    motorL.start(-30) # otherwise run
                    motorR.start(30)
                time.sleep(.2) # take a break
                '''



                #LINE FOLLOWING



                # DRIVE STRAIGHT LMAO
                '''
                motorL.start(-50)
                motorR.start(50)
                print("Going straight lmao")

                time.sleep(.2)
                '''



                # ROTATE PLATFORM
                '''
                value = button.value
                up = 1

                if value == True and up == True:
                    motorPlatform.run_for_degrees(-90)
                    up = 0
                    value = 0
                    time.sleep(1)
                if value == True and up == False:
                    motorPlatform.run_for_degrees(110)
                    up = 1
                    value = 0
                    time.sleep(1)

                '''

            except IOError: # stop if error
                print ("\nError occurred while attempting to read values.")
                motorL.stop()
                motorR.stop()
                #motorPlatform.stop()
                break

    except KeyboardInterrupt: # stop if keyboard input
        print("\nCtrl+C detected. Exiting...")
        motorL.stop()
        motorR.stop()
        print("Motor tryig to stop")


if __name__ == '__main__':
    main()


