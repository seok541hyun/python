
def sphere_area(diameter, material, thickness):
    if material == '유리':
        density  = 2400
    elif material == '알루미늄':
        density = 2700
    else:
        density = 7850
        
    r = diameter / 2
    area = 2 *  3.14 * r**2
    volume = area * (thickness/100)
    mass =  volume * density
    weight = mass * 0.38
    return area,weight

while True:
    try:
        
        diameter = float(input("지름을 입력해주세요: "))
        if diameter <= 0:
            print("지름은 0보다 커야합니다")
            continue
    except ValueError:
        print("오류:지름은 반드시 숫자로 입력해야 합니다.")
        continue   
        
    material = input("원하시는 재질을 입력해주세요(유리, 알루미늄, 탄소강) :")
    if material not in ['유리', '알루미늄', '탄소강']:
        print("올바른 재질을 입력하세요")
        continue
    
    try:
        thickness = input(("돔의 두께(cm)를 입력해주세요 (enter를 누르면 기본값: 1cm): "))
        if thickness == "":
            
            thickness = 1
        else:
            thickness = float(thickness)
            if thickness  < 0:
                print('두께는 0보다 커야합니다')
                break
    except ValueError:
        print('두께는 숫자로 입력해야합니다.')
        continue
    
    
    
    
    
    a,b = sphere_area(diameter, material, thickness)
    print(f"재질 ⇒ {material}, 지름 ⇒ {diameter}, 두께 ⇒ {thickness}, 면적 ⇒ {a:.3f}, 무게 ⇒ {b:.3f}kg")
    while True:
        another_calculation = input("\n계산을 계속하시겠습니까? (y/n): ").lower()
        if another_calculation in ['y','n']:
            break
        else:
            print('y또는n만 입력해주세요')
    if another_calculation == 'n':
        print('프로그램을 종료합니다')
        break
        

    
    

             