class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.seen = []

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            value = next(self.items)

            if self.ignore_case and isinstance(value, str):
                key = value.casefold()
            else:
                key = value

            if key not in self.seen:
                self.seen.append(key)
                return value

if __name__ == '__main__':
    if __package__:
        from .gen_random import gen_random
    else:
        from gen_random import gen_random

    print(list(Unique([1, 1, 1, 2, 2, 3])))
    print(list(Unique(gen_random(10, 1, 3))))

    words = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']

    print(list(Unique(words)))
    print(list(Unique(words, ignore_case=True)))