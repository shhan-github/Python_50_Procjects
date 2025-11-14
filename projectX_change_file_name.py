import os
import re
from weakref import finalize

# 파일이 들어있는 폴더 경로
folder_path = r"C:\AutoCoder\English_Podcast_Zone3_S2"

# 폴더 내 파일 반복
for filename in os.listdir(folder_path):
    # 파일 전체 경로
    old_path = os.path.join(folder_path, filename)
    #print(old_path)

    # 파일이면 진행 (폴더 제외)
    if os.path.isfile(old_path):
        # 파일명과 확장자 분리
        name, ext = os.path.splitext(filename)
        #print(name)
        #print(ext)

        # 1. 이름 끝에 숫자가 있는지 정규식으로 확인
        num_end = ""
        for ch in reversed(name):
            if ch.isdigit():
                num_end = ch + num_end
            else:
                break

        if not num_end:
            print(f"숫자가 없는 파일: {filename}")
            continue

        # 2. 이름 앞의 숫자 추출
        num_start = ""
        for ch in name:
            if ch.isdigit():
                num_start += ch
            elif ch == '.':
                continue # "1. " 처럼 앞에 숫자+점+공백이 있으면 중단
            else:
                break

        # 3. 앞뒤 숫자가 같으면 건너뛰기
        if num_start == num_end:
            print(f"이미 앞뒤 숫자가 동일 -> 건너 뜀: {filename}")
            continue

        # 새 파일명 만들기
        new_name = f"{num_end}. {name}{ext}"
        #print(new_name)
        new_path = os.path.join(folder_path, new_name)
        #print(new_path)

        # 파일 이름 변경
        os.rename(old_path, new_path)
        print(f"{filename} -> {new_name}")

