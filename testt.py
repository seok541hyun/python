import math # 원주율(pi)을 더 정확하게 사용하기 위해 math 모듈을 가져옵니다.

def sphere_area(diameter, material, thickness): # thickness 기본값은 여기서 제거합니다.
    """반구체의 표면적과 화성에서의 무게를 계산합니다."""
    
    # 재질에 따른 밀도 설정 (단위: kg/m^3)
    # 원래 g/cm^3 단위였지만, 계산 통일을 위해 kg/m^3로 변환합니다. (1 g/cm^3 = 1000 kg/m^3)
    if material == '유리':
        density = 2400
    elif material == '알루미늄':
        density = 2700
    else: # '탄소강'
        density = 7850
        
    # 계산 로직 (단위를 모두 미터(m)로 통일)
    r = diameter / 2
    # [수정] 반구의 겉넓이는 2 * pi * r^2 입니다. 더 정확한 pi 값을 사용합니다.
    area = 2 * math.pi * r**2
    
    # [수정] 부피 계산 시 입력받은 thickness 값을 미터 단위로 변환하여 사용합니다.
    volume = area * (thickness / 100) # cm로 받은 두께를 m로 변환
    
    # 질량(kg) = 부피(m^3) * 밀도(kg/m^3)
    mass = volume * density
    
    # 화성에서의 무게(kg) = 질량 * 화성 중력 가속도 비율
    weight = mass * 0.38
    
    return area, weight

# --- 메인 실행 코드 ---
while True:
    # --- 1. 지름 입력 및 예외 처리 ---
    try:
        diameter = float(input("돔의 지름(m)을 입력해주세요: "))
        if diameter <= 0:
            print("오류: 지름은 0보다 커야 합니다.")
            continue
    except ValueError:
        print("오류: 지름은 반드시 숫자로 입력해야 합니다.")
        continue
        
    # --- 2. 재질 입력 및 예외 처리 ---
    material = input("원하시는 재질을 입력해주세요 (유리, 알루미늄, 탄소강): ")
    if material not in ['유리', '알루미늄', '탄소강']:
        print("오류: 올바른 재질(유리, 알루미늄, 탄소강)을 입력하세요.")
        continue

    # --- 3. (추가) 두께 입력 및 예외 처리 ---
    try:
        thickness = float(input("돔의 두께(cm)를 입력해주세요 (기본값: 1cm): "))
        if thickness <= 0:
            print("오류: 두께는 0보다 커야 합니다.")
            continue
    except ValueError:
        print("오류: 두께는 반드시 숫자로 입력해야 합니다.")
        continue

    # --- 4. 함수 호출 및 결과 출력 ---
    # [수정] 입력받은 thickness 값을 함수에 전달합니다.
    area_result, weight_result = sphere_area(diameter, material, thickness)
    
    # [수정] 출력 시에도 입력받은 thickness 값을 보여줍니다.
    print(f"\n[계산 결과]")
    print(f"재질 ⇒ {material}, 지름 ⇒ {diameter}m, 두께 ⇒ {thickness}cm, 면적 ⇒ {area_result:.3f}㎡, 화성 무게 ⇒ {weight_result:.3f}kg")
    
    # --- 5. (추가) 프로그램 종료 조건 ---
    while True:
        another_calculation = input("\n계산을 계속하시겠습니까? (y/n): ").lower()
        if another_calculation in ['y', 'n']:
            break # y 또는 n을 입력하면 이 루프만 탈출
        else:
            print("오류: y 또는 n만 입력해주세요.")
            
    if another_calculation == 'n':
        print("프로그램을 종료합니다.")
        break # 메인 루프(while True)를 탈출