def solution(sequence, k):
    s = 0  # 수열의 시작점
    total = 0
    answer = []
    min_len = float('inf')
    
    for e in range(len(sequence)):
        total += sequence[e]  # 오른쪽 확장
        
        while total >= k:
            if total == k:
                length = e - s + 1
                
                if length < min_len:
                    min_len = length
                    answer = [s, e]
            
            total -= sequence[s]  # 왼쪽 축소
            s += 1
    
    return answer