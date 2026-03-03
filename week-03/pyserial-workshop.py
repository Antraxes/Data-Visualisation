from serial import Serial
import csv
from datetime import datetime
#	you	should	replace	this	line	with	whatever	your	port
#	is	called	from	inside	Arduino	IDE.	It	will	probably	be
#	different.	Under	Windows,	it	will	be	something	like	COM4.
serial_port	= "COM3"
arduino	= Serial(serial_port, baudrate=115200, timeout=0.1)

data = []

with open('output.csv','w') as output_file:
    while True:
        line_bytes = arduino.readline()
        line_string = line_bytes.decode('ascii').strip()
        print(line_string)
        timestamp = datetime.now().isoformat()
        
        output_file.write(','.join([timestamp, line_string]))
        output_file.write('\n')
