import shutil
import os

# 원본 디렉토리와 대상 디렉토리 지정
source_folder = r"C:\AutoCoder\Source"  # \\ 대신에 \ 를 사용하고 앞에 r 을 붙여준다
target_folder = r"C:\AutoCoder\Destination"

# 대상 디렉토리가 이미 존재하는지 확인하고 없으면 생성
if not os.path.exists(target_folder):
    os.makedirs(target_folder) # 경로에 Destination 디렉토리가 없으면 생성한다.

# 원본 디렉토리의 내용을 대상 디렉토리로 복사
for item in os.listdir(source_folder):  # listdir는 모든 하위 파일 및 디렉토리를 리스트로 반납한다.
    source_item = os.path.join(source_folder, item) # join : 폴더에 item 이름 결합하여 전체 경로를 만든다.
    target_item = os.path.join(target_folder, item)

    # 파일이 이미 존재하면 건너뛰기
    if os.path.exists(target_item):
        print(f"{target_item} 이미 존재하므로 건너뜁니다.")
        continue

    # 파일이 아니라면 폴더를 생성하고 내용 복사
    if os.path.isdir(source_item):  # isdir : 폴더인지 여부 검사
        shutil.copytree(source_item, target_item)   # copytree : 폴더 복사
    else:
        shutil.copy2(source_item, target_item)  # copy2 : 파일 복사. 파일의 메타데이터도 복사한다._y
        print(f"{source_item} 파일을 {target_item}로 복사하였습니다.")

# 전체 백업이 종료되고 안내문 출력
print('-'* 100)
print(f"{source_folder}의 내용이 {target_folder}로 전체 복사가 완료되었습니다.")
print("\n\n종료")


"""
shutil : 파일 및 디렉토리 작업을 수행하기 위한 표준 라이브러리. 복사, 이동, 삭제, 디렉토리 복사 등

shutil.copy()   # 파일을 복사
shutil.move()   # 파일을 이동하거나, 이름을 변경할때
shutil.copytree()   # 디렉토지 전체를 복사

os : 운영체제와 상호 작용하기 위한 여러 함수 제공하는 라이브러리. 파일 시스템에 접근하여 환경 변수,디렉토리 등과 관련된 작업 수행

os.path.join()
os.listdir()

"""