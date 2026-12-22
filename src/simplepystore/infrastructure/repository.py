from simplepystore.domain.entities import Good


class GoodsRepository:
    def __init__(self):
        self.repository: list[Good] = []

    def add_new_good(self, newGood: Good) -> Good:
        self.repository.append(newGood)
        return newGood

    def get_good_by_id(self, id: int) -> Good | None:
        return next((good for good in self.repository if good.id == id), None)

    def get_all_good(self) -> list[Good]:
            return [*self.repository]

    def remove_good_by_id(self, id: int) -> Good | None:
        removeGoods:Good = self.get_good_by_id(id)
        if (removeGoods == None):
            return None
        self.repository = list(filter(lambda good: good.id != id, self.repository))
        return removeGoods
