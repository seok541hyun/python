import numpy as np

    # arr1이 dtype=None, names=True로 로드되었다고 가정
arr1 = np.genfromtxt('mars_base_main_parts-001.csv', delimiter=',', skip_header=1,dtype=None, encoding='utf-8')
arr2 = np.genfromtxt('mars_base_main_parts-002.csv', delimiter=',', skip_header=1,dtype=None,encoding='utf-8')
arr3 = np.genfromtxt('mars_base_main_parts-003.csv', delimiter=',', skip_header=1,dtype=None,encoding='utf-8')
parts = np.concatenate((arr1,arr2,arr3))
    # 1. 배열의 길이 (총 몇 개의 행/데이터 묶음이 있나?)
print(f"배열의 전체 행(row) 개수: {len(parts)}")

    # 2. 배열의 모양 (몇 차원 배열인가?)
    # (1,) 처럼 나오면 1개의 행을 가진 1차원 배열이라는 뜻
print(f"배열의 모양(shape): {parts.shape}")

    # 3. 배열의 구조 (각 성분은 어떻게 생겼나?)
    # 각 열의 이름과 데이터 타입을 보여줌
print(f"배열의 구조(dtype): {parts.dtype}")