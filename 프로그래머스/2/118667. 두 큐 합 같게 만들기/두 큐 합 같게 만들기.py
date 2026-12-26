from collections import deque

def solution(queue1, queue2):
    answer = 0
    cnt = 0
    queue1 = deque(queue1)
    queue2 = deque(queue2)
    sum1 = sum(queue1)
    sum2 = sum(queue2)
    ql = len(queue1)
    
    while cnt < 4 * ql:
        if sum1 == sum2:
            return answer
        elif sum1 > sum2:
            queue2.append(q1 := queue1.popleft())
            sum1 -= q1
            sum2 += q1
        elif sum1 < sum2:
            queue1.append(q2 := queue2.popleft())
            sum2 -= q2
            sum1 += q2
        
        answer += 1
        cnt += 1
    
    return -1