# Problem-solving practice 2 (competition / LeetCode style) - a step up in difficulty.
#
# Most of these are natural fits for a STACK or a QUEUE (this week's data structures).
#
# For EACH problem, work out your problem-solving OUTLINE first - restate the problem,
# try a small example by hand, and sketch your approach - BEFORE you write or generate
# any code. You may use an AI assistant to help implement your plan (see the README),
# but do the thinking first.
#
# Do not rename the functions - the tests use these names.


def eval_rpn(tokens):
    # Outline (write your plan here first):
    # - the main goal is to calculate an expression where the operators come after the numbers
    # - first off, i'll create a stack and loop through everything
    # - if it's a number, turn it into an integer and push, if it's an operator, pop two numbers
    # - then i'll perform the calculation and push the answer
    # - return the remaining number in teh stack
    # TODO: `tokens` is a list of strings in Reverse Polish Notation - either an integer
    #   or one of the operators "+", "-", "*", "/". Evaluate it and return the integer
    #   result. Division should truncate toward zero (int(a / b)).
    #   Example: ["2","1","+","3","*"]  ->  9
    stack = []

    for token in tokens:
        if token == "+" or token == "-" or token == "*" or token == "/":
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                answer = a + b
            elif token == "-":
                answer = a - b
            elif token == "*":
                answer = a * b
            else:
                answer = int(a / b)

            stack.append(answer)

        else:
            stack.append(int(token))

    return stack.pop()


def decode_string(s):
    # Outline:
    # - so the main goal here is to decode a string by repeating the characters insid ethe brackets based on the number before them
    # - i'll create an empty stack, string, and number string
    # - loop through every character
    # - if it's a digit, i'll add it to the number string
    # - then if it's an opening bracket, push the current string and repeat count, reset both variables
    # - if it's a closing one, pop the saved values and repeat the current string
    # - then combine the repeated string with the previous one
    # - if it's a letter i'll add that to the current string
    # - then return the decoded string
    # TODO: decode a string written with the rule k[encoded], meaning `encoded` repeated
    #   k times. The brackets can be nested.
    #   Example: "3[a2[c]]"  ->  "accaccacc"
    stack = []
    current = ""
    number = ""

    for char in s:
        if char.isdigit():
            number += char

        elif char == "[":
            stack.append((current, int(number)))
            current = ""
            number = ""

        elif char == "]":
            previous, repeat = stack.pop()
            current = previous + current * repeat

        else:
            current += char

    return current


def daily_temperatures(temps):
    # Outline:
    # - so in this question, we want to find how much days each day has to wait until there's a warmer temp
    # - i'll create a result list filled up with zeros
    # - then make an empty stack to store indices
    # - loop through every temperature using its index
    # - then while the stack isn't empty and the current temp is warmer than the previous one ill make it pop the previous index from the stack, subtract it
    # then store the difference in the result list
    # - push the current index into the result list, then return the list
    # TODO: for each day, return how many days you'd wait for a WARMER temperature.
    #   Put 0 if no warmer day ever comes.
    #   Example: [73,74,75,71,69,72,76,73]  ->  [1,1,4,2,1,1,0,0]
    result = [0] * len(temps)
    stack = []

    for i in range(len(temps)):
        while len(stack) > 0 and temps[i] > temps[stack[-1]]:
            previous = stack.pop()
            result[previous] = i - previous

        stack.append(i)

    return result


def num_islands(grid):   # Part 4 - stretch (optional)
    # Outline:
    #   ...
    # TODO: `grid` is a list of equal-length strings of "1" (land) and "0" (water).
    #   Count the islands - groups of "1"s connected up/down/left/right (not diagonally).
    #   Example: ["11000","11000","00100","00011"]  ->  3
    pass


def main():
    # Optional scratch space - try your functions here, then run: python lab10.py
    print(eval_rpn(["2", "1", "+", "3", "*"]))   # 9
    print(decode_string("3[a]2[bc]"))
    print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
    pass


if __name__ == "__main__":
    main()
