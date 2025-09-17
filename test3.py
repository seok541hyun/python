import numpy as np
import csv



try:
    # np.loadtxt() 함수를 사용해 각 CSV 파일을 불러옵니다.
    # delimiter=',' : 쉼표로 값이 구분되어 있다는 뜻입니다.
    # skiprows=1 : 첫 번째 줄(제목 줄)은 건너뛰라는 뜻입니다.
    arr1 = np.genfromtxt('mars_base_main_parts-001.csv', delimiter=',', skip_header=1,dtype=None,encoding='utf-8')
    arr2 = np.genfromtxt('mars_base_main_parts-002.csv', delimiter=',', skip_header=1,dtype=None,encoding='utf-8')
    arr3 = np.genfromtxt('mars_base_main_parts-003.csv', delimiter=',', skip_header=1,dtype=None,encoding='utf-8')
    parts = np.concatenate((arr1,arr2,arr3))
    # 최종 결과를 저장할 빈 리스트
    average_list = []
    low_average_list = []
    unique_part_names = np.unique(parts['f0'])
# unique_part_names 배열이 이미 있다고 가정합니다.
    for name in unique_part_names:
        # --- 데이터 가져오기 (이 부분은 동일) ---
        mask = (parts['f0'] == name)
        matching_rows = parts[mask]
        average_strength = np.mean(matching_rows['f1'])

        # --- 원하는 형태로 데이터 가공하기 ---
        # 1. name 변수를 바로 사용하고, .lower() 함수로 소문자로 변환
        clean_name = name.lower()
        
        # 2. round() 함수로 평균값을 소수점 2자리까지만 반올림
        round_average = round(average_strength, 3)
        # ------------------------------------
        clear_average = float(round_average)
        # 3. 깔끔하게 가공된 두 데이터를 리스트에 추가
        average_list.append([clean_name, clear_average])
        
    for average in average_list:
        if average[1] < 50:
            low_average_list.append(average)
    
          
            
    
    with open('parts_to_work_on_csv','w',newline='',encoding = 'utf-8',) as f:
        writer = csv.writer(f)
        writer.writerow(['part','average_strength'])
        
            
        writer.writerows(low_average_list)
    parts2 = np.genfromtxt('parts_to_work_on_csv', delimiter=',', skip_header=1,dtype=None,encoding='utf-8')
    
    parts_name = parts2['f0']
    average_value = parts2['f1']
    parts3 = np.array([parts_name, average_value]).T
    print(parts2.shape)
    print(parts3)
        
        
        
        
        
        
        
        
        
# 최종 결과 확인 (앞 5개만 출력)
     
except FileNotFoundError:
    print("오류: CSV 파일들을 찾을 수 없습니다. 파이썬 파일과 같은 폴더에 있는지 확인해주세요.")
except Exception as e:
    print(f"파일을 읽는 중 에러가 발생했습니다: {e}")
