"""Given an array of integers, calculate the ratios of its elements that are positive, negative, and zero. 
Print the decimal value of each fraction on a new line 6 with places after the decimal.""" 

import math
import os
import random
import re
import sys


def plusMinus(arr):
    
    positive = 0
    negative = 0
    zero = 0 
    n = len(arr)
    for i in range(len(arr)):
        if(arr[i] < 0):
            negative += 1 
        if(arr[i] > 0):
            positive +=1 
        if(arr[i] == 0):
            zero += 1 
        
    p_r = positive/ n 
    n_r = negative/n 
    z_r = zero/n 
    
    print(f"{p_r:.6f}")
    print(f"{n_r:.6f}")
    print(f"{z_r:.6f}")



        

if __name__ == '__main__':
    n = int(input().strip())
    
    arr = list(map(int, input().rstrip().split()))
    plusMinus(arr)
