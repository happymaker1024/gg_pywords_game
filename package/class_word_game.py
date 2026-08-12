import random # 단어 무작위 선택
import time #게임시작 부터 종료까지 총 걸린 시간 측정을 위해
from pygame  import mixer
mixer.init()
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

print(BASE_DIR)
# 클래스 정의
class WordGame:
    # 속성: words, cor_cnt, cnt
    def __init__(self):
        self.words = []
        self.cor_cnt = 0
        self.cnt = 1

    # 메서드
    def wordLoad(self):
        try:
            # 파일 읽기
            # path = "../data/word.txt"
            path = BASE_DIR / "data" / "word.txt"
            with open(path, "r", encoding="UTF8") as file:
                read_words = file.readlines()

                for word in read_words:
                    # 각 단어의 공백 및 뉴라인 문자 제거
                    word = word.strip()

                    # 각 단어를 words 리스트에 저장
                    self.words.append(word)
        except Exception as err:
            print(f"예외가 발생했습니다. {err}")
            exit()


    def gameRun(self) : 
        # 게임 시작 싸인 받기
        input_ready = input("준비? 게임을 하려면 엔트, 종료하려면(q)를 입력하세요 >> ")
        if input_ready == "q":
            exit()

        # 게임 횟수 카운트 변수
        # cnt = 1
        # cor_cnt = 0 # 정답 카운트
        # 게임 시작 시간
        start = time.time()
        while self.cnt <= 5 :
            # 문제 번호 출력
            print(f"Question #{self.cnt}")

            # word 하나가 랜덤하게 뽑아서 제시 : q
            random.shuffle(self.words)
            q = random.choice(self.words)
            print(q)

            q = q.strip()
            # 게이머가 입력 : answer
            answer = input()

            # 입력 워드의 양쪽 공백 삭제
            answer = answer.strip()
            if q == answer :
                self.cor_cnt = self.cor_cnt + 1

                try:
                    # 띵똥 소리 출력
                    path = BASE_DIR / 'assets/good.wav'
                    mixer.music.load(path) # 단어를 맞췄을 때의 소리파일 로딩
                    mixer.music.play() # 소리 출력
                    time.sleep(0.5)  # sec
                except Exception as err:
                    print(f"예외가 발생했습니다. {err}")
                print()

            else:
            # 틀린 경우
                try:
                    # 삐 소리 출력
                    path = BASE_DIR / 'assets/bad.wav'
                    mixer.music.load(path) # 단어를 맞췄을 때의 소리파일 로딩
                    mixer.music.play() # 소리 출력
                    time.sleep(0.5)  # sec
                except Exception as err:
                    print(f"예외가 발생했습니다. {err}")
            self.cnt = self.cnt + 1
      

        end = time.time()
        # 총 걸린 시간
        self.et = round((end - start), 3)


    def scorePrint(self):
        print(f"게임종료 : 맞춘 갯수 {self.cor_cnt}, 걸린 시간 {self.et}")

    def run(self):
        # - 워드 파일을 로딩하여 words 리스트에 대입하는 기능 모듈화 : wordLoad()
        self.wordLoad()
        # - 워드 게임 실행하는 기능 모듈화 : gameRun()
        self.gameRun()

        # - 게임 결과 출력 : scorePrint
        self.scorePrint()

        # 파일저장 하기, result.csv
        # output/result.csv
        # output이 존재하지 않으면 폴더 생성, 있으면 파일저장.
        
        # csv 파일 저장 형태
        # 맞춘갯수,걸린기간
        # 3,2.456
        # 4,3.123

if __name__ == "__main__":
    # 게임 객체화
    wg = WordGame()
    # 객체를 통한 게임 실행
    wg.run()

