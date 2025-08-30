data = []
risk_keyword =['explosion', 'unstable', 'leak', 'high temp', 'Oxygen']
risk_logs = []  
try:
    with open("mission_computer_main.log", "r", encoding= "UTF-8") as f:
      
      
        lines = f.readlines()
        for line in lines:
            clearline = line.strip()
            splitdata = clearline.split(',')
            data.append(splitdata)
            
        sorteddata = sorted(data, reverse=True)
        for log in sorteddata:
            if len(log) >= 3:
                message = log[2]
                for risk in risk_keyword:
                    if risk in message:
                        risk_logs.append(log)
                        break
        with open('risk_analysis.txt', 'w', encoding='utf-8') as f:
            f.write("## 위험 감지 로그 목록 ##\n\n")
            for logs in risk_logs:
                # 리스트를 다시 문자열로 합쳐서 파일에 쓰기
                f.write(','.join(logs) + '\n')

        print("risk_analysis.txt 파일 생성이 완료되었습니다.")
        
except FileNotFoundError:
    print("파일을 찾을 수 없습니다")    

