import random

# utilizing random.sample to guarantee distinct values
# [for non-unique values, we can use random.randint(1,20)]
number_collection = random.sample(range(1, 21), 10)

comprehension_under_ten = [value for value in number_collection if value < 10]

filtered_under_ten = list(filter(lambda value: value< 10,  number_collection))

if __name__ == '__main__':
    print("Generated Numbers:", number_collection)
    print("Numbers under 10 (comprehension):", comprehension_under_ten)
    print("Numbers under 10 (filter):", filtered_under_ten)