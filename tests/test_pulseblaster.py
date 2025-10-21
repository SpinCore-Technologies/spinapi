from pulseblaster import PulseBlaster
ns = 1.0
ms = 1000000.0
BRANCH = 6

def test():

    pb = PulseBlaster()

    # Pulses
    pulse0 = [(0, 20 * ns), (1, 20 * ns), (0, 20 * ns), (1, 20 * ns), (0, 20 * ns)]
    pulse1 = [(0, 20 * ms), (1, 20 * ms), (0, 20 * ms), (1, 20 * ms), (0, 20 * ms)]

    # Channel 0
    pb.set_channel(0, pulse0)
    # Channel 1
    pb.set_channel(1, pulse1)
    # Channel 2
    pb.set_channel(2, pulse0)
    # Channel 3
    pb.set_channel(3, pulse1)
    # Channel 4
    pb.set_channel(4, pulse0)
    # Channel 5
    pb.set_channel(5, pulse1)
    # Channel 6
    pb.set_channel(6, pulse0)
    # Channel 7
    pb.set_channel(7, pulse1)
    # Channel 8
    pb.set_channel(8, pulse0)
    # Channel 9
    pb.set_channel(9, pulse1)
    # Channel 10
    pb.set_channel(10, pulse0)
    # Channel 11
    pb.set_channel(11, pulse1)

    pb.visualize_channels()

    start = pb.compile_channels()

    pb.add_inst(0x000000, BRANCH, start, 1000 * ms)

    pb.program()
    pb.reset()
    pb.start()

    input("Press enter to continue... ")

    pb.stop()
