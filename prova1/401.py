'''
401. Binary Watch (Easy)

A binary watch has 4 LEDs on the top to represent the hours (0-11), and 6 LEDs on the bottom to represent the minutes (0-59). Each LED represents a zero or one, with the least significant bit on the right.

Given an integer turnedOn which represents the number of LEDs that are currently on (ignoring the PM), return all possible times the watch could represent. You may return the answer in any order.

- The hour must not contain a leading zero.

- The minute must consist of two digits and may contain a leading zero.
'''

class Solution(object):
    def leds(self, h, m):
        return bin(h).count('1') + bin(m).count('1')
    
    def timeToString(self, h, m):
        m = ('0'+str(m))[-2:]
        return f'{h}:{m}'
    
    def readBinaryWatch(self, turnedOn):
        output = list()
        for h in range(12):
            for m in range(60):
                if self.leds(h, m) == turnedOn:
                    output.append(self.timeToString(h, m))
        return output
