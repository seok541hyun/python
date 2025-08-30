import json
import pprint
def read_data():
  
  try:
    with open("mission_computer_main.log", "r", encoding= "UTF-8") as f:
          lines = f.readlines()
          for line in lines:
            line1 = line.strip()
            print(line1)
  except FileNotFoundError:
    print("파일을 찾을 수 없습니다")
  except UnicodeDecodeError:
    print("오류: 파일의 인코딩이 UTF-8이 아닙니다. 파일을 확인해주세요.")

def list_data(): 
  data = []
  try:
    with open("mission_computer_main.log", "r", encoding= "UTF-8") as f:
          lines = f.readlines()
          for line in lines:
            line1 = line.strip()
            line2 = line1.split(',')
            data.append(line2)
            
          
            
          
            
    return data        
  except FileNotFoundError:
    print("파일을 찾을 수 없습니다")
  except UnicodeDecodeError:
    print("오류: 파일의 인코딩이 UTF-8이 아닙니다. 파일을 확인해주세요.")  

def time(a):
  sorteddata = sorted(a, reverse=True)

    
  return sorteddata



def dict_list(b):
  log_dict = {}
  for item in b[1:]:
    if len(item) >= 3:
      key = item[0]
      value = item[2]
      log_dict[key] = value
  
  return log_dict
def json_list(c):
  try:
    with open('mission_computer_main.json','w',encoding = 'UTF-8') as f:
          json.dump(c,f,ensure_ascii=False,indent = 4)
  except FileNotFoundError:
    print("오류: mission_computer_main.json 파일을 찾을 수 없습니다.")
  except UnicodeDecodeError:
    print("오류: 파일의 인코딩이 UTF-8이 아닙니다. 파일을 확인해주세요.")
def risk(timedata):
  try:
    
    risk_keywords =['explosion', 'unstable', 'leak', 'high temp', 'Oxygen']
    risk_logs = [] 
    for log in timedata:
      if len(log) >= 3:
        message = log[2]
        for risk_keyword in risk_keywords:
          if risk_keyword in message:
            risk_logs.append(log)
    with open('risk_analysis.txt', 'w', encoding='utf-8') as f:
              f.write("## 위험 감지 로그 목록 ##\n\n")
              for logs in risk_logs:
                  # 리스트를 다시 문자열로 합쳐서 파일에 쓰기
                  f.write(','.join(logs) + '\n')    
  except FileNotFoundError:
    print("파일을 찾을 수 없습니다")
  except UnicodeDecodeError:
    print("오류: 파일의 인코딩이 UTF-8이 아닙니다. 파일을 확인해주세요.")    
def research():
  try:
    with open('mission_computer_main.json', 'r', encoding='utf-8') as f:
        log_dict = json.load(f)
    search_keyword = input("검색할 키워드를 입력하세요:")
    found = False
    for timestamp,message in log_dict.items():
      if search_keyword in message:
        print(f'{timestamp} {message}' )
        found = True
    if not found:
      print("해당키워드를 찾을 수 없습니다")
  except FileNotFoundError:
    print("파일을 찾을수없습니다")    
  except UnicodeDecodeError:
    print("오류: 파일의 인코딩이 UTF-8이 아닙니다. 파일을 확인해주세요.")      
  





menu_text = """
--- 메뉴 ---
1. 파일 전체 내용 출력
2. 리스트객체 출력
3. 시간역순으로 출력
4. 사전객체 출력
5. json파일 저장
6. 위험 키워드 로그 파일로 저장
7. 특정한 문자열을 포함한 로그 검색기능 
원하는 작업의 번호를 입력하세요: """

while True:
  choice = input(menu_text)
  if choice == '1':
    read_data()
  elif choice == '2':
    log_data = list_data()
    pprint.pprint(log_data)
  elif choice == '3':
    log_data = list_data()
    time_data = time(log_data)
    pprint.pprint(time_data)
  elif choice == '4':
    log_data = list_data()
    time_data = time(log_data)
    dict_data =  dict_list(time_data)
    pprint.pprint(dict_data)
  elif choice == '5':
    log_data = list_data()
    time_data = time(log_data)
    dict_data =  dict_list(time_data)
    json_list(dict_data)
  elif choice == '6':
    log_data = list_data()
    time_data = time(log_data)
    risk(time_data)
  elif choice == '7':
    
    research()
  else:
    print("잘못된 번호입니다")
    