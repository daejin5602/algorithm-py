def find_max_num(array): #1. 하나의 원소를 다른 원소들과 비교해서 최대값인지 분석하기
    # 이 부분을 채워보세요!
    # for number in array:
    #     is_max_num=True
    #     for compare_num in array:
    #         if number < compare_num:
    #             is_max_num=False
    #     if is_max_num:
    #         return number
    max_number = array[0] # 하나의 변수를 잡아서 그 변수와 비교하며 가장 큰 수를 찾는 방법.

    for number in array:
        if number > max_number:
            max_number = number
    return max_number


print("정답 = 6 / 현재 풀이 값 = ", find_max_num([3, 5, 6, 1, 2, 4]))
print("정답 = 6 / 현재 풀이 값 = ", find_max_num([6, 6, 6]))
print("정답 = 1888 / 현재 풀이 값 = ", find_max_num([6, 9, 2, 7, 1888]))