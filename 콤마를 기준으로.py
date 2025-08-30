

data = []
try:
    with open("mission_computer_main.log", "r", encoding= "UTF-8") as f:
      
      
        lines = f.readlines()
        for line in lines:
            clearline = line.strip()
            splitdata = clearline.split(',')
            data.append(splitdata)
          
            print(splitdata)
except FileNotFoundError:
    print("파일을 찾을 수 없습니다")
