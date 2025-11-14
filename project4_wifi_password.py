import subprocess # subprocess 는 외부 shell에 명령을 내리고 결과값을 가져온다.

# 무선 네트워크 프로필 정보를 얻는다.
data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('UTF-8').split('\n')
#   subprocess.check_output(...)은 cmd 외부 프로세스인 netsh, ... 를 실행 후 출력값을 가져 온다.
#   출력은 바이트 형식이며 decode(..) 통해 UTF-8로 디코딩 한다.
#   split(\n) 메서드는 문자열을 주어진 구분자 (개행문자 \n)로 나누어, 리스트로 각각을 리턴한다
#   print(type(data)) -> data 는 리스트. split() 없으면 str

# 프로필 이름만 추출한다.
profiles = [i.split(':')[1][1:-1] for i in data if "모든 사용자 프로필" in i]
# data의 각 요소는 '    모든 사용자 프로필 : HYUNDAI1\r' 라고 되어 있음. 그래서 모든 사용자 프로필이라고 적힌 요소만 우선 for문으로 뽑아낸 후
# '    모든 사용자 프로필 : HYUNDAI1\r'에서 와이파이 이름만 뽑아내어 profiles에 리스트로 넣는다

# 각 프로필의 Wi-Fi 키 정보를 얻는다.
for i in profiles:
    results = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles', i, 'key=clear']).decode('UTF-8').split('\n')
    #print(results)
    results = [b.split(':')[1][1:-1] for b in results if "키 콘텐츠" in b]
    #print(results)
    # 무선 네트워크 프로필의 보안 키 정보를 추출한다
    # b를 : 으로 나누고, 결과에서 두번째 부분을 선택 -> 선택된 부분의 첫번째 무 ㄴ자에서 마지막 두번재 문자까지 슬라이싱
    # 문자열 앞뒤의 불필요한 공백이나 따옴표 등을 제거하고 최종적으로 보안키 정보만을 얻게 된다.

    # 예외 처리를 통해 결과를 출력한다.
    try:
        print("{:<30}|{:<}".format(i, results[0]))
    except IndexError:
        print("{:<30}|{:<}".format(i, ""))