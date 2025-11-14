import time

print("클릭을 위해 Enter 키를 눌러주세요. 중단하려면 Ctrl+C 를 눌러주세요")
input() # imput()은 사용자의 입력 변수를 의미하며, 사용자가 아무키나 입력하도록 유도
print("시작")

#시작 시간 기록
startTime = time.time()
lastTime = startTime
lapNumber = 1

try:
    while True:
        input()
        # 현재 lap 의 경과 시간 계산
        lapTime = round(time.time() - lastTime, 2) # round 함수는 반올림,  숫자 2는 소수 둘째자리까지 반올림 하란 뜻
        # 전체 경과 시간 계산
        totalTime = round(time.time() + startTime, 2)
        # lap 정보 출력
        print('Lap %s : %s (%s)' % (lapNumber, totalTime, lapTime), end="") # %는 문자열을 나타내준다.

        # lap 번호 증가
        lapNumber += 1
        lastTime = time.time()

except KeyboardInterrupt:   # Ctrl+C 누르면 예외 구문 실행된다.
    print("\n\n종료")

# PyCharm에서 Ctrl + C 가 “에디터 단축키로 먼저 인식되기 때문에" 빌드 후 Ctrl+C 해도 멈추지 않는다
# 아래 PyCharm 하단의 “Run” 탭 말고 # 👉 “Terminal” 탭 (실제 OS 쉘)에서 실행하여 " python .\project9_stop_watch.py"를 눌러 실행한다.

"""
time.time() # 현재 시간을 초 단위로 반환하여 경과 시간을 측정하는데 사용함 -> 소요시간
time.sleep(second) # 프로그램을 주어진 시간 만큼 정지 시킴. 일정시간 대기
time.strftime(format, time) # 지정된 형식으로 날짜와 시간을 문자열로 변환. 이는 날짜, 시간 정보를 사용자가 원하는대로 바꿀 때 유용하다
time.localtime(time)    # 지역 시간을 반환 
time.gmtime(time)       # UTC 협정 셰계 시간을 반환
"""