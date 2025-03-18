import random

# using random.sample to ensure uniqueness
# [if no uniqueness, we can use random.randint(1,20)]
rand_list = random.sample(range(1, 21), 10)

list_comprehension_below_10 = [num for num in rand_list if num < 10]

list_filter_below_10 = list(filter(lambda num: num< 10,  rand_list))

if __name__ == '__main__':
    print("Random List", rand_list)
    print("List comprehension below 10", list_comprehension_below_10)
    print("List Filter below 10", list_filter_below_10)