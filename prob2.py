# Read input
n, x = map(int, input().split())   # n = number of coins, x = desired sum
coins = list(map(int, input().split()))  # the coin values

# Define a recursive function to find minimum coins
def min_coins(total):
    # Base cases
    if total == 0:
        return 0    # 0 coins needed to make 0
    if total < 0:
        return -1   # impossible to make negative sum

    # Try using each coin and take the minimum
    answer = float('inf')  # start with a very large number
    for coin in coins:
        result = min_coins(total - coin)  # use this coin
        if result != -1:                  # if making (total-coin) was possible
            answer = min(answer, result + 1)

    # If no coin combination worked, return -1
    return answer if answer != float('inf') else -1

# Call the function and print the result
print(min_coins(x))
