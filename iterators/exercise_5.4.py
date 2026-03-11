def check_id_valid(id_number):
    numbers = [int(char) for char in str(id_number)]
    
    for i in range(1, len(numbers), 2):
        if i % 2 != 0:
            numbers[i] *= 2

    for i in range(len(numbers)):
        if numbers[i] > 9:
            numbers[i] = sum([int(char) for char in str(numbers[i])])

    if sum(numbers) % 10 == 0:
        return True
    return False


class IDIterator:
    def __init__(self, id):
        self._id = id
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self._id == 999999999:
            raise StopIteration
        self._id += 1
        return self._id
    
def generator(id):
    while id <= 999999999:
        id += 1
        if check_id_valid(id):
            yield id


def main():
    id = int(input("Enter ID: "))
    iter_or_gen = input("Generator or Iterator? (gen/it)? ")
    if iter_or_gen == "it":
        iterator = iter(IDIterator(id))
        count = 0
        while count < 10:
            value = next(iterator)
            if check_id_valid(value):
                count += 1
                print(value)
    elif iter_or_gen == "gen":
        count = 0
        gen = generator(id)
        for i in range(10):
            value = next(gen)
            print(value)


if __name__ == "__main__":
    main()