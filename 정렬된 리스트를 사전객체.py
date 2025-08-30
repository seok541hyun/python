import json
import pprint
data = []   
log_dict = {}

try:
    with open("mission_computer_main.log", "r", encoding= "UTF-8") as f:
      
      
        lines = f.readlines()
        for line in lines:
            clearline = line.strip()
            splitdata = clearline.split(',')
            data.append(splitdata)
            
        sorteddata = sorted(data, reverse=True)
        for item in sorteddata[1:]:
            if len(item) >= 3:
                key = item[0].strip()
                value = item[2].strip()
                log_dict[key] = value
        print(log_dict) 
    with open('mission_computert_main.json','w',encoding = 'UTF-8') as f:
        json.dump(log_dict,f,ensure_ascii=False,indent = 4)    
except FileNotFoundError:
    print("파일을 찾을 수 없습니다")    
except Exception as e:
    print(f"오류가 발생했습니다: {e}")
