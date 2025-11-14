import yt_dlp

# 다운로드 받고 싶은 유튜브 동영상의 URL 들을 입력합니다.
urls = {"https://mypikpak.com/s/VNuYkvYx6mmsHmv9aC_rQeOao1/AAAAACPfPJQfB0h4qE_qvZKdo1_VNu","https://mypikpak.com/s/VNuYkvYx6mmsHmv9aC_rQeOao1/AAAAACPfPJQfB0h4qE_qvZKdo1_VNu"}
"""
# English Podcast Zone 3 - Season 2 : 66 Episodes
urls_32 = ( "https://youtu.be/Yvb-1H9kdeI?si=IV0mbtdypNmG7Pdw", "https://youtu.be/KniVq5fsbSY?si=v_V8TB3I-n8VwS8I",
        "https://youtu.be/DCCRf27EC1Y?si=HzlldeNkG5Ncoa5K", "https://youtu.be/qGA4wP3YObc?si=55UaTiAF1K6UoKr9",
        "https://youtu.be/HKioUxUQFIo?si=E8qlg5escP5lryxN", "https://youtu.be/FKSk78GNc6Q?si=-2nbqlnMpayj534a",
        "https://youtu.be/dcwWteinqG0?si=doGzVPmGvIQ8x080", "https://youtu.be/QmiJjK8PG5g?si=nB5Vc4EXyASmDaqF",
        "https://youtu.be/A6jTWxfHZpw?si=GYG6_EndPH5lJTv-", "https://youtu.be/fPmBis4VE-w?si=SQvB_z7WSf1zzZLu", # 10
        "https://youtu.be/v2of7uFh3tY?si=ybUZvBSbpC_yu6tE", "https://youtu.be/KWn87l6ISwQ?si=z67z95Kv5fK0aVaa",
        "https://youtu.be/jxOakxZE0pg?si=V-Vi-oMGDVkgKTE6", "https://youtu.be/M35A_aWWU9Q?si=G5n-ZVKRBlCz4Kvy",
        "https://youtu.be/EMBX818nTao?si=zlIaaHUKz0-r-gg1", "https://youtu.be/uVjBNfQoTmc?si=dEIKztZrgwQMk0Rm",
        "https://youtu.be/XyvLW1LRUMk?si=Y6SIimTCOm6w79Vn", "https://youtu.be/WnvmPGuftqI?si=va-qJdLJt2sovSo-",
        "https://youtu.be/soqRjfNQ6Cc?si=Ywl_y4y5jRrQl5rg", "https://youtu.be/0U6B5SkFjj8?si=5vH4Xt0NgfYQBUf9", # 20
        "https://youtu.be/pCTIWXbfChU?si=Rc42VIpgG039DIDu", "https://youtu.be/SyKxLgJ30Cg?si=rhOSphXJ-JwJYV9d",
        "https://youtu.be/B-ydW_vNLI0?si=BWB52iBcbZxdR233", "https://youtu.be/3v0a_GAGn6Q?si=4_ZsXtkiaVmEeEAT",
        "https://youtu.be/VwpnWHNryvE?si=GG1_WyE8E2s8NiJR", "https://youtu.be/IybT-QO0cR8?si=Ja-SL5r69Ma_ys67",
        "https://youtu.be/4dJsirYXNCU?si=_I5E-zleqOQCsehn", "https://youtu.be/4KMdF8LI45M?si=HmcBEiSE78ofPVIv",
        "https://youtu.be/dcmpVyzWPW0?si=mfVTDpR5v793is0n", "https://youtu.be/9pVHo95jnvY?si=S584Zj9T5DiO362N", # 30
        "https://youtu.be/o8BsGdetkZw?si=iCR3Xr7DZWmswies", "https://youtu.be/va3GkqdNpo8?si=YeDCmm__PFPLGFBp",
        "https://youtu.be/xjxxtatHTvw?si=e3nfDtQ-sgukKGLQ", "https://youtu.be/7cF8F8Bl9CA?si=i6TzkZT9o2NMJLDe",
        "https://youtu.be/3SAiX-0xHdo?si=uDgggdjMLnqRwfel", "https://youtu.be/ghJmL5w-ibE?si=2aFWuRhgsClgVx6b", 
        "https://youtu.be/_og4l6nJIWc?si=srCkDANYkZhVO57y", "https://youtu.be/R_5EcIGrIgY?si=lPU-FUffBfZvpDn-",
        "https://youtu.be/8iiW-M6FhtE?si=fw-vDRg_x4TA0GQb", "https://youtu.be/LsB1ZJpd2-4?si=4-LXb6-F0U9dDc5D", # 40
        "https://youtu.be/e07tRf_V-YY?si=EFoCoMiDEu_pRXJC", "https://youtu.be/nHuxWDVIebE?si=-7JuuhwI-Wn8bAJ7",
        "https://youtu.be/T4Q6vSJSQqk?si=6St42wKovYqQH6DL", "https://youtu.be/pUCuWB46LYo?si=t1-H88NnIlpd1RQP",
        "https://youtu.be/dXTvnyQ9Jo0?si=ZlSoNJfPSJks64pR", "https://youtu.be/vPdffYlyxDQ?si=AQnYcAIv1qTY5pny",
        "https://youtu.be/Vi-acaZviuc?si=jFo9-QOHeOZqGt8y", "https://youtu.be/6P298OQQP0w?si=pAbe5nyK5JSip9Ss",
        "https://youtu.be/73PRnfp13Fw?si=3nztT1zt78YRGltW", "https://youtu.be/46MysR41M2I?si=0mfDZsCVeCqkXcby", # 50
        "https://youtu.be/YMjMQyThKyU?si=n1MZ8eYKEpzK2_OL", "https://youtu.be/2sBGWJNR3ZI?si=U7MEj4XqCilkEXDN",
        "https://youtu.be/aXG0Jbe7p40?si=bKKZpT2GWExIfFQW", "https://youtu.be/nMmFn7ND7ME?si=cMGaSLRh3vzZit8u", 
        "https://youtu.be/p5XKXU7eGnc?si=jj2kl-54Viz_uPka", "https://youtu.be/DbzqeEy6jtU?si=6cCQL0B8iwO-6K50",
        "https://youtu.be/Hij-z6eQaWI?si=RbuSBsZ69doViWna", "https://youtu.be/ya_VNx-0DU0?si=jOmcB73fs_VHiMdL",
        "https://youtu.be/09-2I2X-4wY?si=7zD6VZTQLzsHHkph", "https://youtu.be/puY-vdn3Uo4?si=og07znqcOrE-MMxN", # 60
        "https://youtu.be/sdzq59sWTwA?si=kkK6QENsSKcfZVgR", "https://youtu.be/Csjrm4iI_PE?si=j4RPAktiEglvIEVp",
        "https://youtu.be/pi6tL1ubFCI?si=riTtZXpIqLYI147r", "https://youtu.be/xL_Rame1Waw?si=w0dyczqqmVX1mlTo",
        "https://youtu.be/hsKpttpNYKA?si=NG3a-SEDwL8IrzL3", "https://youtu.be/bddRCaMZ0zI?si=Z4o-_sfkr8WI-DTg",
        "https://youtu.be/w1ztpgs9mEU?si=6J2InxodZRd8tMx_", "https://youtu.be/zDoufsOVnME?si=EaWZ0b_c0RBhBU6M", """ # 68 / 251028
urls_32 = ("", "", # 70
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 80
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 90
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 100
        "", ""
        "", "",
        "", "",
        "", "",
        "", "", # 110
        "", "",
        "", "",
        "", "",
        "", "",
        "", "") # 120

# English Podcast Zone 2 - Season 1 : 99 Episodes
"""
urls = ("https://youtu.be/b2L8mYj0edo?si=cHJr72itHutGpBXt", "https://youtu.be/VMz5wu6B4z4?si=tZakAPflCPhp_s0z",
        "https://youtu.be/5MD5kmEGEk0?si=Vyir3nW6yWtbYRUl", "https://youtu.be/tt4X2xSvagk?si=p0DoA8d3TY5CVYa2",
        "https://youtu.be/ctaaJU_Ttu0?si=KZ_La-EQ-FVkbEa4", "https://youtu.be/HxV1_PIc2nY?si=wOacAbdi3TkQmvT7",
        "https://youtu.be/7aaKFgokmDA?si=UHuVurOysGi8nkF2", "https://youtu.be/dK04FWd3Bdc?si=72AI_MF4K8WxhJ92",
        "https://youtu.be/ntwhccBtrxg?si=QGq6g8lyqiEEA83c", "https://youtu.be/AC4j3aSUwvc?si=VcmKaDX1_qi1f8nA", # 10
        "https://youtu.be/0egEGv7zwGQ?si=m2tuWzLykipc9n70", "https://youtu.be/L2e4eWP4F78?si=00Ct5WifSo327hOx",
        "https://youtu.be/o4mqZBlIdxY?si=7m7lpGQbzfjwLZ59", "https://youtu.be/Wk0fLTU0MxI?si=R6zQ35fKx9J25hcU",
        "https://youtu.be/jT-kemMDtj0?si=BYIeqR1d8DCCNgNP", "https://youtu.be/2V1fD9_eZQI?si=EoexGgbagplhLg6C",
        "https://youtu.be/Go1V9s-veq0?si=VaplQR6vnnDsUjpH", "https://youtu.be/7f2InwHrGOs?si=hf9Uvk_1NRPrGyX7",
        "https://youtu.be/hPE2EiYAZWw?si=dYJrC9CspnqacWwl", "https://youtu.be/A6gvD3ty8lI?si=UKbBEuqYxhFVuqH-", # 20
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 30
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 40
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 50
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 60
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 70
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 80
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 90
        "", "",
        "", "",
        "", "",
        "", "",
        "") # 99
"""
for url in urls:
    # youtubeDL 객체를 생성하며 outtmpl 옵셥으로 다운로드 받을 위치를 저장합니다.
    ydl = yt_dlp.YoutubeDL({"outtmpl": r"C:\AutoCoder\%(title)s.%(ext)s"})

    # 동영상의 메타데이터를 딕셔너리 형태로 저장합니다.
    info_dict = ydl.extract_info(url, download=True)

    # 동영상이 다운로드 완료 될 때 까지 기다립니다.
    #ydl.download([url])

    # 동영상의 제목과 파일 경로를 출력합니다.
    print("제목 : ", info_dict['title'])
    print("재생시간(초) : ", info_dict['duration'])

# 디버깅 : 다운을 두번 받는다 이유는???

"""
urls = ("", "",
        "", "",
        "", "",
        "", "",
        "", "", # 10
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 20
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 30
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 40
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 50
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 60
        "", "", 
        "", "",
        "", "",
        "", "",
        "", "", # 70
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 80
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 90
        "", "",
        "", "",
        "", "",
        "", "",
        "", "", # 100
        "", "") # 102
"""

####################################################################################################################
"""
# English Podcast Zone 3 - Season 1 : 102 Episodes
urls_31 = ("https://youtu.be/480vvkavnrg?si=R9G5Xjr36EjRF6Y2", "https://youtu.be/id1K6j1Thp8?si=d3B4sA_kuWImiSJI",
        "https://youtu.be/dvyrBWfBWO4?si=Mt5WT6g8P_AuFYvg", "https://youtu.be/D3hRqNCXnVc?si=Px1RZxEE3IvrSlgS",
        "https://youtu.be/cp4AgDq2aNE?si=GqCi72weKVdaKq2C", "https://youtu.be/t9j3IOT_oXs?si=YHWzbqc7gsTfsvhP",
        "https://youtu.be/5-WPXsY2AA8?si=2sM5-ojkbT-l8eMm", "https://youtu.be/TNapUhdx838?si=zgAEvnjshvJL0lgj",
        "https://youtu.be/2n8JU5EThpM?si=MPJXfDamfpHFG-s2", "https://youtu.be/KZtlNX_0ujk?si=V9pJC6g7oeYleLEP", # 10
        "https://youtu.be/sKDwQdWh0YM?si=avgeRrYyKvU2y6k2", "https://youtu.be/qBhSZHm0vS0?si=7ZT0VXyJYoyoYI6x",
        "https://youtu.be/1krtjWuSLoI?si=mSOG2BSS3ofGoKG_", "https://youtu.be/6TgCvGecGQw?si=J9uBvJAjcS2psazB",
        "https://youtu.be/XRTjWHgZBvw?si=PEgLbSSmW0erYeu9", "https://youtu.be/lKZgEC_sQCo?si=O3TSLY__4DNvL72H",
        "https://youtu.be/dEKDJq3UhqY?si=dIAvWcLwdcySBaGT", "https://youtu.be/xg9KDcDzm1o?si=EjNePFkO3Y40r6NR",
        "https://youtu.be/4uyaV5x5IsE?si=K7kxoJQqSebHx4dd", "https://youtu.be/lSwoNDpp2_I?si=GGfhNZlrcOE8cpGn", # 20
        "https://youtu.be/f-AWl85SExU?si=mM6dwOq63QnskJcW", "https://youtu.be/C3riT3nvDf8?si=MYES9Lf8dE1vk5pp",
        "https://youtu.be/yL-Usy-OUiw?si=4tS1JbkCgFeoYC0-", "https://youtu.be/QBB-JMdVbPY?si=zhtg5-k50iqQY2DL",
        "https://youtu.be/ZrxL3Jpj3Mg?si=a03gNQhpCbivu_8e", "https://youtu.be/rsTwogwPb5E?si=nzCHftECASynRldM",
        "https://youtu.be/OxZ-RS7oEgA?si=txZ451LxGKiG_tYQ", "https://youtu.be/0dnPwqOy_88?si=dvzNvvRaFVumeJVO",
        "https://youtu.be/fcI-Y2tKXpQ?si=IX5dgAWhRvTluzRe", "https://youtu.be/GMsq5hoAViA?si=a68sxrHJojQWU_M4", # 30
        "https://youtu.be/QC4MuFJFsOM?si=MLtYZNx1SzaXjuSP", "https://youtu.be/1KX6IAsgxEo?si=5_vrypoX2PSoRk4O",
        "https://youtu.be/Xuux3hsLrp0?si=ndvna-Ci5a0xhZfz", "https://youtu.be/yePipTof7U4?si=6ETpT5Oo0SSzoqh0",
        "https://youtu.be/ylFCh1qeJlI?si=QAdIgWac7EeltrFt", "https://youtu.be/pxu_NPCh0uM?si=QbVD_m-6C7kH98s1",
        "https://youtu.be/MYTyozkWyeY?si=W2V2xDwKbG7D6XJB", "https://youtu.be/0tQ2di8aMxM?si=LQPHWY-YEhog-9ix",
        "https://youtu.be/b2VeKN4-rts?si=RJdfKRGseRF_kg5S", "https://youtu.be/FqsO14uwbAk?si=vty8_px9ing2zlby", # 40
        "https://youtu.be/JYa5d0_JYN0?si=gaC43HxAuOe8yqYn", "https://youtu.be/l7FjPK0XvC8?si=MT4TbWnyVwj5Y6Hf",
        "https://youtu.be/-ZwDWVamV8Y?si=5pYpVtzZfUyBbb8D", "https://youtu.be/oopPkiaCUeI?si=M4ikLXlk0RUyIkDz",
        "https://youtu.be/KN9aYVxnblc?si=h_poXGhGkt_c-Qzz", "https://youtu.be/_dNdb9sgccQ?si=Io2jPrO1dmPYVcK0",
        "https://youtu.be/KN9aYVxnblc?si=mnTJYXG3Mgontw3L", "https://youtu.be/_dNdb9sgccQ?si=9yBZ65xI_2VFWcfW",
        "https://youtu.be/kqmZBywLyv0?si=4hdyNhjsvAcTfWZF", "https://youtu.be/d5nOa-f149I?si=PIaBgWNRHF9TrIsS", # 50
        "https://youtu.be/T0mbNTs-r8w?si=rrMXnwhW0tCyRnSZ", "https://youtu.be/xNRbqoXmmHs?si=OX80MRzybwFCCFCS",
        "https://youtu.be/YQuSC2L82EQ?si=lsAV1WNMGweb4Wp2", "https://youtu.be/ZAyOhIhzRj4?si=_naqZVzmk-S5u8co",
        "https://youtu.be/2vqcp2olOJU?si=McryvmoOHqEaMxmp", "https://youtu.be/1lPCsod50Ww?si=YddRqQGkNYr44eW6",
        "https://youtu.be/ZkYkr8z6Rc8?si=LfOcrkRyjNl-l4d4", "https://youtu.be/SvPgAFdOUJU?si=LvVpvBzsQtRKUW2Z",
        "https://youtu.be/H_kQLGeJU8E?si=NUkQBEpdC0YM6Sg9", "https://youtu.be/oaeMRvVI4aI?si=d9XyrT4sN8zI20Pu", # 60
        "https://youtu.be/A6I0A1abTXw?si=-kMr8-9Ql5ICuOhb", "https://youtu.be/epI0kwxjfus?si=WKfbP4B1b1l1oZET",
        "https://youtu.be/9MO5FDpkKaY?si=vLxWMPZLc-aFDP10", "https://youtu.be/B5v9XWTIzsU?si=v6ZI5lyZzXVimwyo",
        "https://youtu.be/zCTqZlt4wDE?si=uES3XWGF7NiUK5mf", "https://youtu.be/K7XlLA_09yk?si=84oDxF4BDOaoKOJU",
        "https://youtu.be/kl21VDnwbUw?si=yOYPVVlbe1wcGSsV", "https://youtu.be/IIT3uInPmgU?si=2cUkW_uI_uizy0nT",
        "https://youtu.be/CZCsPmWtfcg?si=eMeUYNvuwv2yt4Ru", "https://youtu.be/nwNea1ubplE?si=lcjyAZzcy7m1m0FF", # 70 
        "https://youtu.be/_KKO5j1WX8s?si=BzmSSG4S7nvkAcDM", "https://youtu.be/wBgvxh77WsA?si=oUiMOJ4maB6vhxEZ",
        "https://youtu.be/8hDrRmOgxGU?si=Q9FGSVJBLtLToyF7", "https://youtu.be/-ZcDp1A4Hts?si=mDjaVUf0Nrjf9v_j",
        "https://youtu.be/5KTbXdyXBx4?si=HemtggC8rC21E41R", "https://youtu.be/-1MCDg0ZdmI?si=TGCjF5pJH9SQmQyQ",
        "https://youtu.be/c9pI4k-tAlA?si=ztx4jZwqCQn5Kw4Q", "https://youtu.be/lmiZfb5gSqM?si=1PGHU-xsDhgkqSxu",
        "https://youtu.be/8lXSU1rXwyQ?si=nVO7SV_Q6sntESLM", "https://youtu.be/D1VahisTflI?si=U65hEnUFyJcysewc", # 80
        "https://youtu.be/cmg5emyNTG0?si=vbuI6DD6F5P3xK5V", "https://youtu.be/JIp8JCcuH3w?si=jPujbUBauyEzl1ag",
        "https://youtu.be/MF2IHJ6ljPA?si=LijzA61w--1Tx8WS", "https://youtu.be/jaz5rl-CgxY?si=-82mp65G6N6KXNZG",
        "https://youtu.be/iEAJeI81JCE?si=I1-b_Mz8Ut6hJzqp", "https://youtu.be/FdgJg-1fTn4?si=1GtyDvd87wpRHBCx",
        "https://youtu.be/qlSmfjiW2yI?si=q0Bx-tUU72HUmfXT", "https://youtu.be/X83W42pGqGE?si=S1v6ueOZwXmWM_qI",
        "https://youtu.be/5pnsnhIYr00?si=ujayFzVnquWyYdQB", "https://youtu.be/W8ju37g-TDI?si=GpEhJ0ViqyTgJmFF", # 90
        "https://youtu.be/5YzaXiVaIF8?si=jAD-n0ygy2XoocnD", "https://youtu.be/pMsEh8ekcbY?si=kGQeHr4FUsHsm2Zf",
        "https://youtu.be/NAySHdGTVKM?si=AF2FLJN1TZbOnNgo", "https://youtu.be/VAQm-55mKvE?si=gMeBzFP3EzZdRTNJ",
        "https://youtu.be/M1hI8jm63YU?si=SifXMMOe6lb4L2_M", "https://youtu.be/JOWDvnaYIjE?si=2tIrHfm4BG4ZLJAC",
        "https://youtu.be/xWq9QIR8aa8?si=3GnaS6rDFuqrfkyr", "https://youtu.be/X1vR3ytGb2Y?si=pm74my3Vrxcm3luR", 
        "https://youtu.be/eX5JCXaKPsI?si=AqWoMYubr0q9zJAk", "https://youtu.be/wqub6AZIZ1g?si=rB_MUeHwZgY5ChCw", # 100
        "https://youtu.be/2DwxeDHDa2U?si=4YdHMRr0W4ckgZPa", "https://youtu.be/QVbA4q8bqis?si=sF_8DPLbyeTlUXte") # 102
"""
