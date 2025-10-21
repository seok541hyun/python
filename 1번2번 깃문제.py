def q1() -> str:
    """
    'new'라는 이름의 새 브랜치를 생성하고, 즉시 해당 브랜치로 전환(checkout)합니다.
    """
    # 'checkoout'의 오타를 'checkout'으로 수정했습니다.
    return "git checkout -b new"

def q2() -> str:
    """
    가장 최근의 커밋을 수정(amend)합니다. 
    -m "message" 옵션을 사용하여 커밋 메시지를 "message"로 변경합니다.
    """
    # 'amend'는 옵션이므로 앞에 '--'를 붙여 '--amend'로 수정했습니다.
    # 제약사항에 맞게 -m 옵션 뒤의 메시지는 쌍따옴표로 감쌌습니다.
    return 'git commit --amend -m "message"'

def q3() -> str:
    """
    진행 중이던 브랜치 병합(merge) 작업에 문제가 생겼을 때,
    병합을 중단하고 병합 시작 전의 상태로 되돌립니다.
    """
    return "git merge --abort"

def q4() -> str:
    return 'git fetch'
def q5() -> str:
    return 'git branch -u orgin/new-feature'
def q6() -> str:
    return 'git reset --soft HEAD^'
# 각 함수가 올바른 값을 반환하는지 확인하기 위한 코드
print(f"1번 문제 정답: {q1()}")
print(f"2번 문제 정답: {q2()}")
print(f"3번 문제 정답: {q3()}")