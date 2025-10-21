#         sums = {
                                                                                            #     'mars_base_internal_temperature': 0,
                                                                                            #     'mars_base_external_temperature': 0,
                                                                                            #     'mars_base_internal_humidity': 0,
                                                                                            #     'mars_base_external_illuminance': 0,
                                                                                            #     'mars_base_internal_co2': 0,
                                                                                            #     'mars_base_internal_oxygen': 0
                                                                                            # }     
        
            
            
                                                                                        #             input_thread = threading.Thread(target=self.input_func   )
                                                                                        #             input_thread.start()
                                                                                                    
                                                                                        #             while self.is_running:
                                                                                        #                 self.sensor.set_env()
                                                                                                        
                                                                                                        
                                                                                        #                 self.env_values = self.sensor.env_values
                                                                                        #                 print(json.dumps(self.env_values,indent=4, ensure_ascii=False))
                                                                                        #                 self.history.append(self.env_values.copy())
                                                                                                        
                                                                                                    
                                                                                        #                 time.sleep(5)
                                                                                        #                 if time.time() - self.last_average_time >= 15:
                                                                                        #                     print("--- 5-Minute Average Report ---")
                                                                                        #                     for a in self.history:
                                                                                        #                         for key,value in a.items():
                                                                                        #                             sums[key] += value
                                                                                        #                     for b,c in sums.items():
                                                                                        #                         d = c / len(self.history)
                                                                                        #                         print(f"{b} : {d}")
                                                                                                            
                                                                                        #                     self.history.clear()
                                                                                        #                     self.last_average_time = time.time()
                                                                                        #                     sums = {
                                                                                        #     'mars_base_internal_temperature': 0,
                                                                                        #     'mars_base_external_temperature': 0,
                                                                                        #     'mars_base_internal_humidity': 0,
                                                                                        #     'mars_base_external_illuminance': 0,
                                                                                        #     'mars_base_internal_co2': 0,
                                                                                        #     'mars_base_internal_oxygen': 0
                                                                                        # } 