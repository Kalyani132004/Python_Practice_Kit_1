"""Camel Case is a naming style common in many programming languages. In Java, method and variable names 
typically start with a lowercase letter, with all subsequent words starting with a capital letter 
(example: startThread). Names of classes follow the same pattern, except that they start with a capital letter (example: BlueCar).
Your task is to write a program that creates or splits Camel Case variable, method, and class names.""" 

import sys 

for line in sys.stdin:
    op, typ, t = line.strip().split(";")
    if op == "S":
        if typ == "M":
            t = t[:-2] 
            
        result = t[0].lower()
        for ch in t[1:]:
            if ch.isupper():
                result += " " + ch.lower()
            else:
                result += ch 
                
        print(result.strip()) 
    else:
        
        words= t.split() 
        
        if typ == "C":
            result = "".join(word.capitalize() for word in words)
        else:
            result = words[0].lower()
            for word in words[1:]:
                result += word.capitalize()
            
            if typ == "M":
                result += "()" 
        print(result)