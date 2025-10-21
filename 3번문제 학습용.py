def read_log(path:str='mission_computer_main.log') -> str:
    try:
        with open(path,'r','utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise 
    except UnicodeDecodeError:
        raise
    except Exception:
        raise
def log_to_tuple(log):
    raw_data = log.strip()
    logs = raw_data.split('\n')
    if logs[0] == ('timestamp,event,message'):
        raise ValueError
    pairs = []
    for line in logs[1:]:
        parts = line.split(',',2)
        if len(parts) != 3:
            raise ValueError
        if len(parts[0]) != 19:
            raise ValueError
        pairs.append((parts[0],parts[2]))
    return pairs
def sort_log(tuples):
    return sorted(tuples,key=lambda x:x[0], reverse = True)
def log_to_dict(tuples):
    result = {}
    for timestamp,message in tuples:
        result[timestamp] = message
    return result
def main():
    try:
        log = read_log()
        print(log)
        tuples = log_to_tuple()
        print(tuples)
        sorted_tuples = sort_log()
        print(sorted_tuples)
        dict_log = log_to_dict()
        print(dict_log)
    except FileNotFoundError:
        print('')
    except UnicodeDecodeError:
        print('')
    except ValueError:
        print('')
    except Exception:
        print('')
if __name__ == '__main__':
    main()  
     
