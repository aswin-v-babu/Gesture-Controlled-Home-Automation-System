import pyfirmata

comport = 'COM6'

board = pyfirmata.Arduino(comport)

device_1 = board.get_pin('d:12:o')
device_2 = board.get_pin('d:3:o')


def device(total):
    if total == 0:
        device_1.write(0)
        device_2.write(0)

    elif total == 1:
        device_1.write(1)
        device_2.write(0)

    elif total == 2:
        device_1.write(0)
        device_2.write(1)

    elif total == 3:
        device_1.write(1)
        device_2.write(1)
