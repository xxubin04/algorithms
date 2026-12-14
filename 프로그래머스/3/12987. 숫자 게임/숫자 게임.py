def solution(A, B):
    answer = 0
    b_idx = 0  # B의 숫자를 가리키는 인덱스
    A.sort()
    B.sort()

    for a in A:
        if b_idx == len(B):
            return answer
        
        while b_idx < len(B):
            if a < B[b_idx]:  # B가 A를 이긴다면
                answer += 1
                b_idx += 1
                break
            else:
                b_idx += 1
                
    return answer