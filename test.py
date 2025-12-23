from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

# 1. 크롬 브라우저 실행
# 최신 셀레니움은 별도의 드라이버 다운로드 없이 바로 실행됩니다.
driver = webdriver.Chrome()

try:
    # 2. 네이버 접속
    driver.get("https://www.naver.com")
    print("네이버 접속 성공!")

    # 3.브라우저 뒤로가기,앞으로가기,새로고침 
    driver.back()
    driver.forward()
    driver.refresh()

    
    # 3. 브라우저가 바로 닫히지 않게 5초 동안 대기
    time.sleep(5)

finally:
    # 4. 브라우저 종료
    driver.quit()
    print("테스트 종료")