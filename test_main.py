from selenium import webdriver
from naver_page import NaverPage # 우리가 만든 클래스 불러오기
import time

driver = webdriver.Chrome()

try:
    # 1. 페이지 객체 생성
    naver = NaverPage(driver)

    # 2. 동작 실행
    naver.open()
    print("네이버 접속 성공!")
    time.sleep(3)

    naver.search("기획자 테스트 자동화")
    print("2. 검색어 입력 및 결과 이동")
        
    time.sleep(3)

    naver.go_back()
    print("뒤로가기 완료")

    naver.go_forward()
    print("앞으로가기 완료")

    naver.refresh_page()
    print("새로고침 완료")

    time.sleep(5)

finally:
    driver.quit()
    print("POM 테스트 종료")