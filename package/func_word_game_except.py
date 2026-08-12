import random # 단어 무작위 선택
import time #게임시작 부터 종료까지 총 걸린 시간 측정을 위해
from pygame  import mixer
mixer.init()

print(__name__)

def wordLoad():
    try:
        # 파일 읽기
        path = "./data/word.txt"
        words = []
        with open(path, "r", encoding="UTF8") as file:
            read_words = file.readlines()

            for word in read_words:
                # 각 단어의 공백 및 뉴라인 문자 제거
                word = word.strip()

                # 각 단어를 words 리스트에 저장
                words.append(word)
    except Exception as err:
        print(f"예외가 발생했습니다. {err}")
        exit()
    # print(type(words))
    # print(words)
    return words

# words = wordLoad()

def gameRun(words) : 
    # 게임 시작 싸인 받기
    input_ready = input("준비? 게임을 하려면 엔트, 종료하려면(q)를 입력하세요 >> ")
    if input_ready == "q":
        exit()

    # 게임 횟수 카운트 변수
    cnt = 1
    cor_cnt = 0 # 정답 카운트
    game_time = 0
    # 게임 시작 시간
    start = time.time()
    while cnt <= 5 :
        # 문제 번호 출력
        print(f"Question #{cnt}")

        # word 하나가 랜덤하게 뽑아서 제시 : q
        random.shuffle(words)
        q = random.choice(words)
        print(q)

        a = q.strip()
        # 게이머가 입력 : answer
        answer = input()

        # 입력 워드의 양쪽 공백 삭제
        answer = answer.strip()
        if q == answer :
            # pass
            # cor_cnt 증가
            # cor_cnt += cor_cnt
            cor_cnt = cor_cnt + 1

            try:
                # 띵똥 소리 출력
                mixer.music.load('assets/good.wav') # 단어를 맞췄을 때의 소리파일 로딩
                mixer.music.play() # 소리 출력
                time.sleep(0.5)  # sec
            except Exception as err:
                print(f"예외가 발생했습니다. {err}")
            print()

        else:
        # 틀린 경우
            try:
                # 삐 소리 출력
                mixer.music.load('assets/bad.wav') # 단어를 맞췄을 때의 소리파일 로딩
                mixer.music.play() # 소리 출력
                time.sleep(0.5)  # sec
            except Exception as err:
                print(f"예외가 발생했습니다. {err}")
        cnt = cnt + 1

        

    end = time.time()
    # 총 걸린 시간
    et = round((end - start), 3)

    return cor_cnt, et

# cor_cnt, et = gameRun(words)


def scorePrint(cor_cnt, et):

    print(f"게임종료 : 맞춘 갯수 {cor_cnt}, 걸린 시간 {et}")


if __name__ == "__main__":
    # print(__name__)s
    # - 워드 파일을 로딩하여 words 리스트에 대입하는 기능 모듈화 : wordLoad()
    words = wordLoad()
    # - 워드 게임 실행하는 기능 모듈화 : gameRun()
    cor_cnt, et = gameRun(words)
    # - 게임 결과 출력 : scorePrint
    scorePrint(cor_cnt, et)
