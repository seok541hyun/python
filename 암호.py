from itertools import product
import zipfile
import string
import time
import zlib
import multiprocessing

def worker(start_char):
    """
    각 CPU 코어(작업자)가 실행할 작업입니다.
    'start_char'로 시작하는 5자리 조합만 테스트합니다.
    """
    zip_filename = 'emergency_storage_key.zip'
    possible_chars = string.digits + string.ascii_lowercase
    
    combinations_5_digits = product(possible_chars, repeat=5)
    
    try:
        with zipfile.ZipFile(zip_filename, 'r') as zip_file:
            for combo_tuple in combinations_5_digits:
                guess = start_char + "".join(combo_tuple) 
                
                try:
                    zip_file.extractall(pwd=guess.encode('utf-8'))
                    
                    # (진짜 성공!)
                    # ★★★ 누가 찾았는지(start_char), 무엇을 찾았는지(guess) 반환 ★★★
                    return (start_char, guess) 

                except (RuntimeError, zlib.error, zipfile.BadZipFile):
                    # 모든 종류의 실패(가짜 신호 포함)는 무시
                    pass
                    
    except FileNotFoundError:
        print(f"!!! [오류] 작업자 {start_char}: '{zip_filename}' 파일을 찾을 수 없습니다.")
    
    # ★★★ 이 문자로 시작하는 암호를 못 찾으면 (start_char, None) 반환 ★★★
    return (start_char, None)

# --- 메인 코드 실행 ---
if __name__ == "__main__":
    
    print("--- 멀티프로세싱 암호 해독을 시작합니다 (진행 상황 보고 버전) ---")
    
    possible_chars_list = list(string.digits + string.ascii_lowercase) # '0'~'z' (36개)
    total_jobs = len(possible_chars_list)
    jobs_done = 0
    start_time = time.time()

    cpu_cores = multiprocessing.cpu_count()
    print(f"사용 가능한 CPU 코어 수: {cpu_cores}개")
    print(f"총 36개의 작업('0'~'z' 시작)을 {cpu_cores}개의 코어에 분배합니다...")
    print("완료되는 작업부터 순서대로 보고됩니다.")
    
    found_password = None

    # ★★★ pool.map 대신 pool.imap_unordered 사용 ★★★
    with multiprocessing.Pool(processes=cpu_cores) as pool:
        
        # 36개의 작업을 작업자들에게 분배하고, 끝나는 순서대로 결과를 받음
        results_iterator = pool.imap_unordered(worker, possible_chars_list)

        # 3. 36개의 작업 결과를 하나씩 확인
        for start_char, guess_result in results_iterator:
            jobs_done += 1
            
            if guess_result is not None:
                # --- ★ 암호 찾음! ★ ---
                elapsed = time.time() - start_time
                print(f"\n[!!! 최종 성공 !!!] 작업 '{start_char}'가 암호를 찾았습니다!")
                print(f"암호: {guess_result}, 해독 시간: {elapsed:.2f}초")
                found_password = guess_result
                
                # ★★★ 다른 모든 작업자들 즉시 중단! ★★★
                pool.terminate()
                break # for 반복문 탈출
            
            else:
                # --- (암호 못 찾음) ---
                elapsed = time.time() - start_time
                # end="\r" 대신 \n (줄바꿈)으로 각 작업 완료를 기록
                print(f"[진행] 작업 '{start_char}' 완료 (암호 없음). "
                      f"({jobs_done}/{total_jobs} 완료, 경과: {elapsed:.2f}초)")

    # --- 4. 최종 결과 보고 ---
    end_time = time.time()
    elapsed_total = end_time - start_time
    
    print("\n" + "="*30)
    if found_password:
        print(f"--- 작업 성공 ---")
        print(f"최종 암호: {found_password}")
        
        # (멀티프로세싱에서는 pool.terminate()로 중단시키므로
        #  정확한 총 시도 횟수를 알기 어렵습니다. 대신 걸린 시간을 봅니다.)
        
        # 성공한 암호를 파일에 저장
        with open("password.txt", "w", encoding="utf-8") as f:
            f.write(found_password)
        print("암호를 'password.txt' 파일로 저장했습니다.")
        
    else:
        print("--- 작업 실패 ---")
        print("실패: 6자리 조합 내에서 암호를 찾지 못했습니다.")
    
    print(f"총 작업 시간: {elapsed_total:.2f}초")
    print("="*30)