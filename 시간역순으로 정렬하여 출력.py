data = []
try:
    with open("mission_computer_main.log", "r", encoding= "UTF-8") as f:
      
      
        lines = f.readlines()
        for line in lines:
            clearline = line.strip()
            splitdata = clearline.split(',')
            data.append(splitdata)
            
        sorteddata = sorted(data, reverse=True)
        for i in sorteddata:
            print(i)    
except FileNotFoundError:
    print("파일을 찾을 수 없습니다")    
