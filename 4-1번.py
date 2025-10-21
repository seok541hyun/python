from math import pi

MATERIALS = {'유리': 2.4, '알루미늄': 2.7, '탄소강': 7.85}

def sphere_area(diameter: float, material: str, thickness: float = 1.0) -> tuple[float, float]:

    if diameter <= 0 or thickness <=0 or material not in MATERIALS:
        raise ValueError
 #인자 예외 -> 계산 처리 (상수[]잊지마 )
    try: 
        density = MATERIALS[material]
        area_m2 = pi * (diameter ** 2)               # π·d² (m²)
        volume_cm3 = (area_m2 * 10000.0) * thickness      # m²→cm² 후 두께(cm) 곱
        mass_kg = density * volume_cm3 / 1000.0
        mars_weight_kg = mass_kg * 0.38
        return area_m2, mars_weight_kg
    except Exception:
        raise
    
    
def main(): #입력 처리하는 곳 
    try:
        
        d_raw = input('지름(m)을 입력하세요:').strip() #숫자
        d =  float(d_raw)
        if d <= 0:
            raise ValueError
        
        m_raw = input('재질(유리/알루미늄/탄소강)을 입력하세요:').strip() #문자
        if m_raw not in ['유리', '알루미늄', '탄소강']:
            raise ValueError
        
        t_raw = input('두께(cm)를 입력하세요(기본값 1):').strip() #숫자
        t = 1.0 if t_raw == '' else float(t_raw)
        if t <= 0:
            raise ValueError
        
        area_m2, mars_weight_kg = sphere_area(d, m_raw, t)
        print(f'재질 : {m_raw}, 지름 : {d:g}, 두께 : {t:g}, 면적 : {area_m2:.3f}, 무게 : {mars_weight_kg:.3f} kg')

    except ValueError:
        print('Invalid input.')
        return
    except Exception:
        print('Processing error.')
        return
    
if __name__ == '__main__':
    main()