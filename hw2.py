import sys
import math


def get_parameter_vectors():
    '''
    This function parses e.txt and s.txt to get the  26-dimensional multinomial
    parameter vector (characters probabilities of English and Spanish) as
    descibed in section 1.2 of the writeup

    Returns: tuple of vectors e and s
    '''
    #Implementing vectors e,s as lists (arrays) of length 26
    #with p[0] being the probability of 'A' and so on
    e=[0]*26
    s=[0]*26

    with open('e.txt',encoding='utf-8') as f:
        for line in f:
            #strip: removes the newline character
            #split: split the string on space character
            char,prob=line.strip().split(" ")
            #ord('E') gives the ASCII (integer) value of character 'E'
            #we then subtract it from 'A' to give array index
            #This way 'A' gets index 0 and 'Z' gets index 25.
            e[ord(char)-ord('A')]=float(prob)
    f.close()

    with open('s.txt',encoding='utf-8') as f:
        for line in f:
            char,prob=line.strip().split(" ")
            s[ord(char)-ord('A')]=float(prob)
    f.close()

    return (e,s)

def shred(filename):
    #Using a dictionary here. You may change this to any data structure of
    #your choice such as lists (X=[]) etc. for the assignment
    X=dict()
    i = 'A'
    while ord(i) <= ord('Z'):
        X[i] = 0
        i = chr(ord(i)+1)

    with open (filename,encoding='utf-8') as f:
        # TODO: add your code here

        for line in f:
            for chars in line:
                char = chars.upper()
                if char in X.keys():
                    X[char] += 1
        print('Q1')
        for i in X:
            print(i, X[i])
    return X


def cal(X, e, s):  
    x1loge1 = (X['A'] )* math.log(e[0])
    x1logs1 = (X['A']) * math.log(s[0])
    print('Q2')
    print(f'{x1loge1:.4f}')
    print(f'{x1logs1:.4f}')
    print('Q3')

#compute all probabilities
    Fe = math.log(0.6)
    Fs = math.log(0.4)
    i = 0
    for x in X:
        Fe += X[x] * math.log(e[i])
        Fs += X[x] * math.log(s[i])
        i += 1
    print(f'{Fe:.4f}')
    print(f'{Fs:.4f}')
    
    print('Q4')
    if (Fe - Fs) >= 100:
        Pe = 0
    elif (Fe - Fs) <= -100:
        Pe = 1
    else:
        Pe = 1/(1+math.exp(Fs - Fe))
    print(f'{Pe:.4f}')
    

# TODO: add your code here for the assignment
# You are free to implement it as you wish!
# Happy Coding!
def main():
    
    X = shred('letter.txt')
    #X = shred('samples/letter2.txt')
    e,s = get_parameter_vectors()
    cal(X, e, s)

if __name__=="__main__": 
    main()
