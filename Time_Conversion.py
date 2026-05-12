# Given a time in 12-hour AM/PM format, convert it to military (24-hour) time.

#!/bin/python3

import math
import os
import random
import re
import sys


def timeConversion(s):

    text = s[-2:]
    t = s[:-2]
    h,m,ss = t.split(":") 
    
    h = int(h)
    if text  == "AM":
        if h == 12:
            h = 0
    else:
        if h != 12:
            h += 12 
        
    return "{:02d}:{}:{}".format(h,m,ss)
                
              
    
if __name__ == '__main__':

    s = input()

    result = timeConversion(s)

    print(result)
