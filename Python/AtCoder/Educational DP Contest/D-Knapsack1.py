#
# AtCoder Educational DP Contest - D. Knapsack 1
#
#

N, W = map(int, input().split())

# dp[j] stores the maximum value within the weight limit 'j'
dp = [0] * (W + 1)

# Process each item on the fly without storing them in arrays
for _ in range(N):
    w, v = map(int, input().split())

    # Loop stops automatically when j < w, eliminating the internal 'if' check
    for j in range(W, w - 1, -1):
        dp[j] = max(dp[j], dp[j - w] + v)

print(dp[W])
