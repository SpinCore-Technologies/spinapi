# Copyright (c) 2023 SpinCore Technologies, Inc.
# http://www.spincore.com
#
# This software is provided 'as-is', without any express or implied warranty.
# In no event will the authors be held liable for any damages arising from the
# use of this software.
#
# Permission is granted to anyone to use this software for any purpose,
# including commercial applications, and to alter it and redistribute it
# freely, subject to the following restrictions:
#
# 1. The origin of this software must not be misrepresented; you must not
# claim that you wrote the original software. If you use this software in a
# product, an acknowledgement in the product documentation would be appreciated
# but is not required.
# 2. Altered source versions must be plainly marked as such, and must not be
# misrepresented as being the original software.
# 3. This notice may not be removed or altered from any source distribution.
#
# This software was tested using Python 3.9
#
# Version 20250620

# Main driver for testing library

from pulseblaster import PulseBlaster

from _spinapi import BRANCH, ms, ns


def main():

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
    # Channel 12
    pb.set_channel(12, pulse0)

    pb.visualize_channels()

    start = pb.compile_channels()

    pb.add_inst(0x000000, BRANCH, start, 1000 * ms)

    pb.program()
    pb.reset()
    pb.start()

    input("Press enter to continue... ")

    pb.stop()


if __name__ == "__main__":
    main()
