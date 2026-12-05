import os, time
import re
from pathlib import Path
import json
from collections.abc import Callable

def get_inputs(file_path: str) -> dict:
    #current_file_name = __file__.replace("\\", "/").split("/")[-1]
    # Get current day
    current_file_name = Path(file_path).stem
    current_day = ''.join(re.findall(r'\d+', current_file_name))

    if not current_day:
        return {'success': False, 'message': 'No numbers in file name'}
    
    # check if files exist, if not - create
    #base_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = Path(__file__).resolve().parent / "meta" / f"day{current_day}"
    base_dir.mkdir(parents=True, exist_ok=True)

    files = {
        'input1': 'a.txt',
        'test1': 'a_test.txt',
        'input2': 'b.txt',
        'test2': 'b_test.txt',
    }

    result = {'success': True}

    for key, filename in files.items():
        path = base_dir / filename
        path.touch(exist_ok=True)
        result[key] = path.read_text().splitlines()

    return result


def save_results(
        file_name: str, 
        function_name: str,
        is_test: bool, 
        result: str
        ) -> None:
    # Gety day1
    
    # Make file exists
    print("FILENAME: ", file_name)
    base_dir = Path(__file__).resolve().parent / "meta" / file_name
    path = base_dir / "output.json"
    path.touch(exist_ok=True)

    # Get existing data
    if path.stat().st_size == 0:
        data = {}
    else:
        data = json.loads(path.read_text())

    data[f"{function_name}{'_test' if is_test else ''}"] = result

    path.write_text(json.dumps(data, indent=4))

    
    



def timer(func: Callable, is_test: bool = False) -> Callable:
    def time_wrap(*args, **kwargs):
        func_name = func.__name__
        input_type = "test" if is_test else "puzzle"
        

        
        start = time.perf_counter()
        result = func(*args, **kwargs)
        diff = time.perf_counter() - start

        save_results(
            file_name = Path(func.__code__.co_filename).stem,
            function_name = func_name,
            is_test = is_test,
            result = result
        )


        print(f"{func_name}({input_type}): {result}", end= " ")
        print(f"[executed in {diff:4f}s] \n --- ")
    return time_wrap


if (__name__ == '__main__'):
    print(get_inputs(__file__))