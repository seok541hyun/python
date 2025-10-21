import random
import json
import time
import threading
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
        value = ds.get_env(key)
        #print(f'{key} : {value}{unit}')
         

class MissionComputer:
    def __init__(self):
        self.sensor = DummySensor()
        self.is_running = True   
        self.env_values = {}
    def input_func(self):
        d = input('그만하고 싶으면 엔터')
        if d == '':
            
            self.is_running = False 
    def get_sensor_data(self):
            input_thread = threading.Thread(target=self.input_func   )
            input_thread.start()
            
            while self.is_running:
                self.sensor.set_env()
                
                
                self.env_values = self.sensor.env_values
                print(json.dumps(self.env_values,indent=4, ensure_ascii=False))
                
                
            
                time.sleep(5)
            print("종료")
RunCumputer = MissionComputer()
RunCumputer.get_sensor_data()
            