import qrcode

# QR 코드 데이털가 담긴 파일 경로를 설정합니다
QRcodeList = "C:\\AutoCoder\\qrcodeList.txt"  # QR 코드 항목에서 한줄 단위로 지정해 놓은 파일 경로롤 설정합니다.

# 파일을 읽기 모드로 열어서 각 죽의 데이터를 읽어옵니다.
with open(QRcodeList, 'r', encoding='UTF8') as f: # 파일을 읽기 모드로 열람합니다.
    lists = f.readlines() # with 문을 사용하면 파일의 close 처리가 불필요합니다.

    # 각 죽의 데이터에 대해 반 복합니다.
    for item in lists:
        # 양 끝에 공백을 제거합니다.
        item = item.strip()
        print(item)

        # QR 코드를 생성합니다.
        QR_Image = qrcode.make(item)

        # 도메인 이름 추출 및 첫 글자를 대문자로 만들어서 파일명으로 사용합니다.
        domain_name = item.split('.')[1].capitalize()
        # www.naver.com을 '.'으로 나누면 www, naver, com 3개의 리스트가 되고, [1] 은 naver 가 됩니다.
        # capitalize() 하면 naver -> Naver 로 변경됩니다.

        # QR 코드 이미지를 저장할 파일 경로를 설정합니다
        Image = f"C:\\AutoCoder\\{domain_name}.jpg"

        # QR 코드 이미지를 저장합니다.
        QR_Image.save(Image)
"""
s = "aa.bb.cc.dd.ee.ff.gg"
print(f's : {s}')

r0 = s.split()
r1 = s.split('.')
r2 = s.split(sep='.')
r3 = s.split('.')[1]
r4 = s.split('.')[1].capitalize()

print(f"s.split() : {r0}")
print(f"s.split('.') : {r1}")
print(f"s.split(sep='.') : {r2}")
print(f"s.split('.')[1] : {r3}")
print(f"s.split('.')[1].capitalize() : {r4}")
"""