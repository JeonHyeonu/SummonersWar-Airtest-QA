# -*- encoding=utf8 -*-
__author__ = "hyeonu"

from airtest.core.api import *
import time

auto_setup(__file__)

# 팝업 대기 관련 함수
def wait_not_exists(image, timeout=10):
    if not exists(image):
        return

    keyevent("BACK")
    start_time = time.monotonic()
    cnt = 0
    
    while time.monotonic() - start_time < timeout:
        if not exists(image):
            return

        # 3초가 지나도 팝업이 남아 있다면 BACK 한번 재시도
        if time.monotonic() - start_time >= 3 and cnt == 0:
            keyevent("BACK")
            cnt += 1
        sleep(0.5)
    
    raise TimeoutError("팝업 로직 대기시간 초과")

        
# 테스트 시작 로직
if exists(Template(r"tpl1796452116457.png", record_pos=(-0.284, -0.225), resolution=(1280, 720))):
    touch(Template(r"tpl1796452381303.png", record_pos=(0.403, -0.193), resolution=(1280, 720)))
        
shop_popup = Template(r"tpl1796452171342.png", record_pos=(-0.439, 0.173), resolution=(1280, 720))

wait_not_exists(shop_popup)

touch(Template(r"tpl1796444534720.png", record_pos=(0.158, 0.235), resolution=(1280, 720)))

wait(Template(r"tpl1796451112855.png", record_pos=(-0.069, -0.264), resolution=(1280, 720)), timeout=10)

assert_exists(Template(r"tpl1796445459000.png", record_pos=(0.062, -0.027), resolution=(1280, 720)), "TC-01: 몬스터 메뉴 표시 확인")


# TC-02: 몬스터 선택 및 정보 갱신
touch(Template(r"tpl1796450730626.png", record_pos=(-0.214, -0.189), resolution=(1280, 720)))

assert_exists(Template(r"tpl1796450761786.png", record_pos=(0.201, -0.185), resolution=(1280, 720)), "TC-02: 몬스터 A 정보 표시 확인")

touch(Template(r"tpl1796450783265.png", record_pos=(-0.373, 0.05), resolution=(1280, 720)))

assert_exists(Template(r"tpl1796450800268.png", record_pos=(0.18, -0.183), resolution=(1280, 720)) ,"TC-02: 몬스터 B 정보 표시 확인")

assert_not_exists(Template(r"tpl1796450761786.png", record_pos=(0.201, -0.185), resolution=(1280, 720)), "TC-02: 이전 몬스터 정보 잔존 여부 확인")


# TC-03: 상세 정보 탭 전환
touch(Template(r"tpl1796450876080.png", record_pos=(0.058, -0.123), resolution=(1280, 720)))

assert_exists(Template(r"tpl1796450899171.png", record_pos=(0.24, -0.16), resolution=(1280, 720)), "TC-03: 스킬 정보 정상 표시 확인")


# TC-04: 몬스터 메뉴 종료
keyevent("BACK")

assert_exists(Template(r"tpl1796450919312.png", record_pos=(-0.445, -0.035), resolution=(1280, 720)) ,"TC-04: 메인 화면 복귀 확인")