"""Maria plays college basketball and wants to go pro. Each season she maintains a record of her play. 
She tabulates the number of times she breaks her season record for most points and least points in a game. 
Points scored in the first game establish her record for the season, and she begins counting from there."""

#!/bin/python3

import math
import os
import random
import re
import sys



def breakingRecords(scores):

    
    max_s = scores[0]
    min_s = scores[0] 
    
    max_c = 0 
    min_c = 0 
    
    for score in scores[1:]:
        if score > max_s:
            max_s = score 
            max_c += 1
        elif score < min_s:
            min_s = score 
            min_c += 1 
    return(max_c, min_c)
            
    
if __name__ == '__main__':
 

    n = int(input().strip())

    scores = list(map(int, input().rstrip().split()))

    result = breakingRecords(scores)
    print(result)
  
