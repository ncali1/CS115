'''
Created on  Oct 2 2019
@author:    Nicholas Cali
Pledge:    I pledge my honor that I have abided by the Stevens Honor System

CS115 - Lab 5
'''
import time
from cs115 import map

words = []
HITS = 10

memo = {}

def fastED(first, second):
    '''Returns the edit distance between the strings first and second. Uses
    memoization to speed up the process.'''
    if (first, second) in memo:
        return memo[(first, second)]
    elif first == '':
        result = len(second)
    elif second == '':
         result =len(first)
    elif first[0] == second[0]:
        result = fastED(first[1:], second[1:])
    else:
        substitution = 1 + fastED(first[1:], second[1:])
        deletion = 1 + fastED(first[1:], second)
        insertion = 1 + fastED(first, second[1:])
        result = min(substitution, deletion, insertion)
    memo[(first, second)] = result
    return result

def getSuggestions(user_input):
    '''For each word in the global words list, determine the edit distance of
    the user_input and the word. Return a list of tuples containing the
    (edit distance, word).
    Hint: Use map and lambda, and it's only one line of code!'''
    return map(lambda word: (fastED(user_input, word), word), words) 

def spam():
    '''Main loop for the program that prompts the user for words to check.
    If the spelling is correct, it tells the user so. Otherwise, it provides up
    to HITS suggestions.

    To exit the loop, just hit Enter at the prompt.'''
    while True:
        user_input = input('spell check> ').strip()
        if user_input == '':
            break
        if user_input in words:
            print('Correct')
        else:
            start_time = time.time()
            suggestions = getSuggestions(user_input)
            suggestions.sort()
            endTime = time.time()
            print('Suggested alternatives:')
            for suggestion in suggestions[:HITS]:
                print(' %s' % suggestion[1])
            print('Computation time:', endTime - start_time, 'seconds')
    print('Bye')

if __name__ == '__main__':
    # 3esl.txt is the course's word list (not included in this repo);
    # put it next to this file to run the spell checker.
    try:
        f = open('3esl.txt')
    except FileNotFoundError:
        print("Error: 3esl.txt (the word list) was not found next to lab5.py.")
        raise SystemExit(1)
    for word in f:
        words.append(word.strip())
    f.close()
    spam()
