def longestValidParentheses(s: str) -> int:
    max_len = 0
    stack = [-1]  # base index to help compute lengths

    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)
        else:  # ch == ')'
            stack.pop()
            if not stack:
                stack.append(i)  # new base for future substrings
            else:
                max_len = max(max_len, i - stack[-1])

    return max_len


if __name__ == "__main__":
    print(longestValidParentheses("(()"))      # Output: 2
    print(longestValidParentheses(")()())"))    # Output: 4
    print(longestValidParentheses(""))          # Output: 0
    print(longestValidParentheses("()(()"))     # Output: 2
    print(longestValidParentheses("()(())"))    # Output: 6