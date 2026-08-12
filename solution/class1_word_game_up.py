import random
import time
from pygame import mixer


class WordGame:
    def __init__(self):
        mixer.init()

        self.words = []
        self.cor_cnt = 0
        self.game_time = 0

    def word_load(self):
        """단어 파일 읽기"""
        path = "data/word.txt"

        try:
            file = open(path, "r", encoding="UTF8")

        except IOError as err:
            print("I/O error: {0}".format(err))

        else:
            read_words = file.readlines()

            for word in read_words:
                # 각 단어의 줄바꿈 문자 제거
                word = word.rstrip("\n")

                # words 리스트에 저장
                self.words.append(word)

        finally:
            file.close()

        print(self.words)

    def game_run(self):
        """게임 실행"""

        input("게임 시작을 원하시면 Enter키를 눌러주세요!")

        start = time.time()

        cnt = 1

        while cnt <= 5:

            random.shuffle(self.words)
            question = random.choice(self.words)

            print(f"문제 # {cnt}")
            print(question)

            answer = input()

            # 정답 확인
            if str(question).strip() == str(answer).strip():

                print("정답!")

                mixer.music.load("assets/good.wav")
                mixer.music.play()

                self.cor_cnt += 1

            else:

                print("오답!!!")

                mixer.music.load("assets/bad.wav")
                mixer.music.play()

            print("-" * 36)
            print()

            cnt += 1

        # 마지막 효과음이 끝날 때까지 기다림
        while mixer.music.get_busy():
            time.sleep(0.1)

        end = time.time()

        self.game_time = end - start
        self.game_time = format(self.game_time, ".3f")

    def score_print(self):
        """게임 결과 출력"""

        print("-------------게임 종료!-------------")

        # 3개 이상이면 합격
        if self.cor_cnt >= 3:
            print("합격!")
        else:
            print("불합격!")

        print(
            "게임 시간 : {} / 정답 개수 : {}".format(
                self.game_time,
                self.cor_cnt
            )
        )

    def run(self):
        """전체 프로그램 실행"""
        self.word_load()
        self.game_run()
        self.score_print()


if __name__ == "__main__":

    game = WordGame()
    game.run()