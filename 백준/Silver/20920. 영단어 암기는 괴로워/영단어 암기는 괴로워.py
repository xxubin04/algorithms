from collections import defaultdict
import sys
input = sys.stdin.readline

words = defaultdict(int)
words_pair = []
n, m = map(int, input().split())

for i in range(n):
    w = input().rstrip()
    if len(w) >= m:
        words[w] += 1

words_pair = list(words.items())
words_pair.sort(key=lambda x: (-x[1], -len(x[0]), x[0]))

print('\n'.join(w for w, c in words_pair))