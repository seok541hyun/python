import pickle # 이진 파일 처리를 위한 pickle 모듈 가져오기
import pprint
try:
    # --- 1. CSV 파일 읽기 및 데이터 처리 ---
    with open("Mars_Base_Inventory_List.csv", "r", encoding="UTF-8") as f:
        next(f) # 제목 줄 건너뛰기
        all_data = []
        lines = f.readlines()
        for line in lines:
            line1 = line.strip()
            # 빈 줄은 건너뛰기
            if not line1:
                continue
            line2 = line1.split(',')
            line2[-1] = float(line2[-1]) # 마지막 값을 숫자로 변환
            all_data.append(line2)
            print(line2)
        print('전체내용출력')

    # --- 2. 데이터 정렬 및 필터링 ---
    # 위험도(마지막 값) 기준으로 내림차순 정렬
    sorteddata = sorted(all_data, key=lambda data: data[-1], reverse=True)
    
    # 위험도가 0.7 이상인 데이터만 필터링
    index_data = []
    for data in sorteddata:
        if data[-1] >= 0.7:
            index_data.append(data)
            print(data)

    # --- 3. 필터링된 데이터를 CSV(텍스트 파일)로 저장 ---
    with open("Mars_Base_Inventory_danger.csv", "w", newline='', encoding="UTF-8") as f:
        for a in index_data:
            str_list = [str(item) for item in a]
            f.write(','.join(str_list) + '\n')
    
    print("성공: 'Mars_Base_Inventory_danger.csv' 파일이 생성되었습니다.")

    # --- 4. (보너스) 필터링된 데이터를 이진 파일로 저장 ---
    with open("Mars_Base_Inventory_List.bin", "wb") as f_bin: # 'wb'는 이진 쓰기 모드
        pickle.dump(index_data, f_bin)
        
    print("성공: 'Mars_Base_Inventory_List.bin' 파일이 생성되었습니다.")

    # --- 5. (보너스) 저장한 이진 파일을 다시 읽어서 출력 ---
    with open("Mars_Base_Inventory_List.bin", "rb") as f_bin: # 'rb'는 이진 읽기 모드
        loaded_data = pickle.load(f_bin)
    pprint.pprint(loaded_data)
    print("\n--- 이진 파일에서 읽어온 데이터 ---")
    

# --- 예외 처리 블록 ---
except FileNotFoundError:
    print("오류: 'Mars_Base_Inventory_List.csv' 파일을 찾을 수 없습니다. 파일 경로를 확인해주세요.")
except (ValueError, IndexError) as e:
    print(f"오류: 파일 데이터 처리 중 문제가 발생했습니다. CSV 파일 형식이 올바른지 확인해주세요. (에러: {e})")
except Exception as e:
    print(f"알 수 없는 오류가 발생했습니다: {e}")
    