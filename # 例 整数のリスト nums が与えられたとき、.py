# 例 整数のリスト nums が与えられたとき、
#最大値とその 最初の位置（インデックス） を返す関数を作成せよ。
nums = [3, 5, 2, 5, 1]
# 出力 → (5, 1)

def find_max_with_index(nums):
    max_val = nums[0]
    idx = 0
    for i, v in enumerate(nums):
        if v > max_val:
            max_val = v
            idx = i
    return max_val, idx

# 実行例
print(find_max_with_index([3, 5, 2, 5, 1]))

#整数配列 nums の中で 偶数の個数 を
#数えて返す関数を作成せよ。
def count_even(nums):
    count = 0
    for v in nums:
        if v % 2 == 0:
            count += 1
    return count

print(count_even([1, 4, 3, 8, 10, 7]))


#整数リスト nums と整数 key が与えられたとき、
#key の最初の位置を返す関数を作成せよ。
#見つからない場合は -1 を返すこと。
def linear_search(nums, key):
    for i, v in enumerate(nums):
        if v == key:
            return i
    return -1

print(linear_search([5, 2, 8, 7], 8))


#整数のリスト nums を 昇順に並べ替える 関数を、
#バブルソート で実装せよ。
def bubble_sort(nums):
    n = len(nums)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums

print(bubble_sort([5, 2, 9, 1, 4]))



#整数の 2 次元リスト matrix が与えられたとき、
#非 0 の要素 を (行, 列, 値) のタプルで返す関数を作成せよ。
def extract_nonzero(matrix):
    result = []
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] != 0:
                result.append((i, j, matrix[i][j]))
    return result

m = [
    [3, 0, 0],
    [0, 2, 0],
    [1, 0, 4]
]
print(extract_nonzero(m))


#整数 n の 階乗 を再帰で求める関数を作成せよ。
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

#整数 n が 素数かどうか を判定する関数を作成せよ。
#True/False を返すこと。
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(17))

#文字列 s を逆順にして返す関数を作成せよ。
def reverse_string(s):
    return s[::-1]

print(reverse_string("FE2025"))

#昇順 にソートされた整数配列 nums と key が与えられたとき、
#二分探索で位置を返す関数を作成せよ（見つからなければ -1）。
def binary_search(nums, key):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == key:
            return mid
        elif nums[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1

print(binary_search([1, 3, 5, 7, 9], 7))

