"""Итератор для плоского представления списка списков."""


class FlatIterator:
    """Итератор, разворачивающий список списков в плоский вид."""

    def __init__(self, list_of_list):
        """Сохранить исходный список списков."""
        self.list_of_list = list_of_list

    def __iter__(self):
        """Обнулить индексы перед началом обхода."""
        self.outer_index = 0
        self.inner_index = 0
        return self

    def __next__(self):
        """Вернуть следующий элемент вложенного списка."""
        while self.outer_index < len(self.list_of_list):
            current_list = self.list_of_list[self.outer_index]
            if self.inner_index < len(current_list):
                item = current_list[self.inner_index]
                self.inner_index += 1
                return item
            self.outer_index += 1
            self.inner_index = 0
        raise StopIteration


def test_1():
    """Проверить работу класса FlatIterator."""
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
        FlatIterator(list_of_lists_1),
        ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == [
        'a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None
    ]


if __name__ == '__main__':
    test_1()