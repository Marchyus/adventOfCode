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
    base_dir = Path(__file__).resolve().parent / "inputs" / f"day{current_day}"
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


def save_results():
    pass


def timer(func: Callable, input_type: str | None = None) -> Callable:
    def time_wrap(*args, **kwargs):
        func_name = func.__name__
        input_cat = f"{input_type if input_type else ''}"

        start = time.time()
        result = func(*args, **kwargs)
        diff = time.time() - start
        print(f"{func_name}({input_cat}): {result}", end= " ")
        print(f"[executed in {diff:4f}s] \n --- ")
    return time_wrap


if (__name__ == '__main__'):
    print(get_inputs(__file__))