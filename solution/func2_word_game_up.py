# 업그레이드 내용
 #1. 사용자가 직접 원하는 play횟수 입력 (범위 1~100)
 #2. 입력값 범위 유효성판단 (1~100 범위내 숫자가 아닌 경우, 숫자가 아닌경우)
 #3. 정답률(grade)로 5그룹으로 나눠 평가 메세지 출력

import random, time
from pygame  import mixer
mixer.init()

def wordLoad():
    words = []
    path = "data/word.txt"
    file = open(path,"r")

    try: 
        # file = open(path,"r",encoding='UTF8')
        # read_words = file.readlines()
        with open(path,"r",encoding='UTF8') as file:
            read_words = file.readlines()
            for word in read_words:
                word = word.rstrip("\n")
                words.append(word)
    except IOError as err:
        print("I/O error:{0}".format(err))
    finally:
        file.close()
    print(words)
    return words

def gameRun(words):
    start = time.time()   # 경과 시간(Elapsed Time)
    cnt = 1
    cor_cnt = 0
    while cnt <= int(user_num):   
        random.shuffle(words)  
        q = random.choice(words) 
        print(f"문제 # {cnt}") 
        print(q) 
        answer = input() 
        print() 

        if str(q).strip() == str(answer).strip():
            print("성공!") 
            mixer.music.load('assets/good.wav')  # 맞을 때의 소리 파일
            # print("good!") #소리출력여부 확인
            mixer.music.play()
            cor_cnt += 1
        else:
            print("실패!!!")
            mixer.music.load('assets/bad.wav')  # 틀렸을 때의 소리 파일
            mixer.music.play()

        cnt += 1
    end = time.time() 

  
    game_time = end - start 
    game_time = format(game_time, ".3f")

    print('-----------게임종료!수고하셨습니다!-----------')
    return game_time, cor_cnt

def scorePrint(user_name, game_time, cor_cnt):

    # 정답률(grade)로 5그룹으로 나눠 평가 메세지 출력
    
    grade = int(cor_cnt/int(user_num))
    if grade == 1.0:
        print(f"{user_name}님은 타자의 신!")
    elif 0.8 <= grade:
        print(f"{user_name}님의 타자 실력은 훌륭합니다!")
    elif 0.6 <= grade:
        print(f"{user_name}님 조금 더 연습이 필요합니다.!")
    elif 0.4 >= grade :
        print(f"{user_name}님 더 많이 노력하세요!")
    elif grade < 0.4:
        print("기초부터 다시!")
    # 게임시간, 정답개수 안내 메세지
    print(f"{user_name}님 게임 시간 : {game_time} / 정답 개수 : {cor_cnt}")


if __name__ == "__main__":

    # 사용자 이름, 숫자 정확하게 받기
    while True:
        user_name = input("사용자 이름을 입력하세요. >> ")
        user_num = input("입력한 값은 1 ~ 100 사이의 숫자가 아닙니다. 다시 입력해 주세요. >> ")
        #입력값 범위 유효성판단 (1~100 범위내 숫자가 아닌 경우, 숫자가 아닌경우)
        if user_num.isdigit() == True and (int(user_num) >= 1 and int(user_num) <= 100): 
            # load word file 
            break
        else:
            continue

    words = wordLoad()
    print("준비! 시작!")
    game_time, cor_cnt = gameRun(words)
    scorePrint(user_name, game_time, cor_cnt)

