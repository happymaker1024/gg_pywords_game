import random
import time
from pygame import mixer


class WordGame:
    def __init__(self):
        mixer.init()

        self.user_name = ""
        self.user_num = 0
        self.words = []
        self.cor_cnt = 0
        self.game_time = 0

    def input_user_info(self):
        """사용자 이름과 플레이 횟수 입력"""
        while True:
            self.user_name = input("사용자 이름을 입력하세요. >> ")

            user_num = input(
                "플레이 횟수를 입력하세요. (1 ~ 100) >> "
            )

            if user_num.isdigit() and 1 <= int(user_num) <= 100:
                self.user_num = int(user_num)
                break

            print("입력한 값은 1 ~ 100 사이의 숫자가 아닙니다. 다시 입력해 주세요.")

    def word_load(self):
        """단어 파일 읽기"""
        path = "data/word.txt"

        try:
            with open(path, "r", encoding="UTF8") as file:
                read_words = file.readlines()

                for word in read_words:
                    word = word.rstrip("\n")
                    self.words.append(word)

        except IOError as err:
            print("I/O error: {0}".format(err))

        print(self.words)

    def play_sound(self, sound_file):
        """효과음 재생"""
        mixer.music.load(sound_file)
        mixer.music.play()

    def game_run(self):
        """게임 실행"""
        start = time.time()

        cnt = 1

        while cnt <= self.user_num:

            random.shuffle(self.words)
            question = random.choice(self.words)

            print(f"문제 # {cnt}")
            print(question)

            answer = input()
            print()

            if question.strip() == answer.strip():
                print("성공!")
                self.play_sound("assets/good.wav")
                self.cor_cnt += 1

            else:
                print("실패!!!")
                self.play_sound("assets/bad.wav")

            # word 맞추기 횟수 카운트
            cnt += 1

        # 마지막 효과음이 끝날 때까지 기다림
        while mixer.music.get_busy():
            time.sleep(0.1)
            
        end = time.time()

        self.game_time = format(end - start, ".3f")

        print("-----------게임종료! 수고하셨습니다!-----------")

    def score_print(self):
        """게임 결과 및 평가 출력"""

        grade = self.cor_cnt / self.user_num

        if grade == 1.0:
            print(f"{self.user_name}님은 타자의 신!")

        elif grade >= 0.8:
            print(f"{self.user_name}님의 타자 실력은 훌륭합니다!")

        elif grade >= 0.6:
            print(f"{self.user_name}님 조금 더 연습이 필요합니다!")

        elif grade >= 0.4:
            print(f"{self.user_name}님 더 많이 노력하세요!")

        else:
            print(f"{self.user_name}님 기초부터 다시!")

        print(
            f"{self.user_name}님 게임 시간 : "
            f"{self.game_time} / 정답 개수 : {self.cor_cnt}"
        )

    def run(self):
        """게임 전체 실행 흐름"""
        self.input_user_info()
        self.word_load()

        print("준비! 시작!")

        self.game_run()
        self.score_print()


if __name__ == "__main__":
    game = WordGame()
    game.run()