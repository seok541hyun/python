import json

try:
    # 1. JSON 파일 읽기
    with open('mission_computer_main.json', 'r', encoding='utf-8') as f:
        log_dict = json.load(f)
        
    # 2. 사용자에게 검색어 입력받기
    search_keyword = input("검색할 로그 키워드를 입력하세요: ")
    
    print(f"\n--- '{search_keyword}' 검색 결과 ---")
    
    # (수정 1) "결과 없음" 깃발을 먼저 내려둡니다.
    found = False 
    
    # 3. 딕셔너리 순회하며 검색
    for timestamp, message in log_dict.items():
        if search_keyword in message:
            # 4. 결과 출력
            print(f"[{timestamp}] {message}")
            # (수정 2) 결과를 하나라도 찾았으면 깃발을 올립니다.
            found = True
            
    # 5. 검색 결과가 없을 경우 안내 (반복문이 끝난 뒤에 딱 한 번만 확인)
    if not found:
        print("해당 키워드를 포함한 로그를 찾을 수 없습니다.")

except FileNotFoundError:
    print("오류: mission_computer_main.json 파일을 찾을 수 없습니다. main.py를 먼저 실행해주세요.")
except Exception as e:
    print(f"알 수 없는 오류가 발생했습니다: {e}")