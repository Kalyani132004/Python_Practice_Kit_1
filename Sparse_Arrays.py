""" There is a collection of input strings and a collection of query strings. For each query string, 
determine how many times it occurs in the list of input strings. Return an array of the results. """ 

import math
import os
import random
import re
import sys


def matchingStrings(strings, queries):

    
    result = [] 
    for querie in queries:
        count = strings.count(querie) 
        result.append(count) 
    return result
    
if __name__ == '__main__':

    strings_count = int(input().strip())

    strings = []

    for _ in range(strings_count):
        strings_item = input()
        strings.append(strings_item)

    queries_count = int(input().strip())

    queries = []

    for _ in range(queries_count):
        queries_item = input()
        queries.append(queries_item)

    res = matchingStrings(strings, queries)

    print(res) 
