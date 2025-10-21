import json
import time
import threading
import random
import platform
import psutil  git 
import json
import os
import multiprocessing

class DummySensor:

    def __init__(self):

        self.env_values = {}

    def set_env(self):

        self.env_values['mars_base_internal_temperature'] = random.randint(18,30)
        self.env_values['mars_base_external_temperature'] = random.randint(0,21)
        self.env_values['mars_base_internal_humidity'] = random.randint(50,60)
        self.env_values['mars_base_external_illuminance'] = random.randint(500,715)
        self.env_values['mars_base_internal_co2'] = random.uniform(0.02,0.1)
        self.env_values['mars_base_internal_oxygen'] = random.randint(4,7)
    def get_env(self,name):
        return self.env_values[name],self.env_values

       

   





sensor_list = [

    ('mars_base_internal_temperature', '도'),
    ('mars_base_external_temperature', '도'),
    ('mars_base_internal_humidity', '%'),
    ('mars_base_external_illuminance', 'W/m2'),
    ('mars_base_internal_co2', '%'),
    ('mars_base_internal_oxygen', '%')

]




         



class MissionComputer:

    def __init__(self):

        self.sensor = DummySensor()
        self.is_running = True  
        self.env_values = {}
        self.history = []
        self.last_average_time = time.time()
        self.os_name = platform.system()
        self.os_version = platform.release()
        self.cpu_type = platform.machine()
        self.cpu_cores = os.cpu_count()
        self.physical_cpu_cores = psutil.cpu_count(logical=False)
        self.memory = psutil.virtual_memory()
        self.total_memory_gb = round(self.memory.total / (1024**3), 2)
        self.dict_list = {}
        self.dict_list1 = {}
  
    def get_sensor_data(self,stop_event):
    
    
        while not stop_event.is_set():

            self.sensor.set_env()
         
            self.env_values = self.sensor.env_values
            print(json.dumps(self.env_values,indent=4, ensure_ascii=False))
            stop_event.wait(5)
                                                                                               
    def get_mission_computer_info(self,stop_event):

        self.dict_list['운영체계'] = self.os_name
        self.dict_list['운영체계 버전'] = self.os_version
        self.dict_list['CPU 타입'] = self.cpu_type
        self.dict_list['CPU 코어 수 (물리)'] = self.physical_cpu_cores
        self.dict_list['메모리 크기'] = self.total_memory_gb
     
        while not stop_event.is_set():    

            print(json.dumps(self.dict_list,indent=4, ensure_ascii=False))

            stop_event.wait(20)        

    def get_mission_computer_load(self,stop_event):

        while not stop_event.is_set():
            self.cpu_usage = psutil.cpu_percent(interval=1)
            self.memory = psutil.virtual_memory()
            self.memory_percent = self.memory.percent
            self.dict_list1 ['CPU 실시간 사용량'] = self.cpu_usage
            self.dict_list1 ['메모리 실시간 사용량'] = self.memory_percent                          
            print(json.dumps(self.dict_list1,indent=4, ensure_ascii=False))      
            stop_event.wait(20)            

def stop(stop_event):

    stop_signal = input("그만하고 싶으면 엔터:")

    if stop_signal == "":

        stop_event.set()

        print("프로그램을 종료합니다")
         
def multy_thread():
    RunComputer = MissionComputer()
    stop_event = threading.Event()
    t_get = threading.Thread(target=RunComputer.get_sensor_data,args=(stop_event,))
    t_load = threading.Thread(target=RunComputer.get_mission_computer_info,args=(stop_event,))        
    t_info = threading.Thread(target=RunComputer.get_mission_computer_load,args=(stop_event,))
    t_stop = threading.Thread(target=stop,args=(stop_event,))
    t_get.start()  
    t_load.start()
    t_info.start()
    t_stop.start()  
    t_get.join()  
    t_load.join()
    t_info.join()
    t_stop.join()
def multy_proccess():
    stop_event = multiprocessing.Event()
    runComputer1 = MissionComputer()
    runComputer2 = MissionComputer()
    runComputer3 = MissionComputer()
    p1 = multiprocessing.Process(target=runComputer1.get_mission_computer_info,args=(stop_event,))
    p2 = multiprocessing.Process(target=runComputer2.get_mission_computer_load,args=(stop_event,))
    p3 = multiprocessing.Process(target=runComputer3.get_sensor_data,args=(stop_event,))
    p1.start()
    p2.start()
    p3.start()
    a = input("그만하고 싶으면 엔터:")
    if a == "":
        stop_event.set()
        print("프로그램을 종료합니다")
    p1.join()
    p2.join()
    p3.join()
def main():
    a = input("원하시는 기능 선택 1)더미센서 클래스 값 확인2)멀티쓰레드,3)멀티 프로세싱:")
    if a == '1':
        ds = DummySensor()
        ds.set_env()
        sensor_list = [

('mars_base_internal_temperature', '도'),
('mars_base_external_temperature', '도'),
('mars_base_internal_humidity', '%'),
('mars_base_external_illuminance', 'W/m2'),
('mars_base_internal_co2', '%'),
('mars_base_internal_oxygen', '%')

] 
        for key,unit in sensor_list:

            value,_ = ds.get_env(key)

            print(f'{key} : {value}{unit}')
    elif a == '2':
        
        multy_thread()
    elif a == '3':
        multy_proccess()
    else:
        print("잘못된입력입니다")
      
if __name__ == '__main__':
    main()
            
    