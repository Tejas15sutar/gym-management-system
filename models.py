class Member:
    def __init__(self, id, name, age, phone, plan, fees, join_date=None, end_date=None):
        self.id = id
        self.name = name
        self.age = age
        self.phone = phone
        self.plan = plan
        self.fees = fees
        self.join_date = join_date
        self.end_date = end_date


class Trainer:
    def __init__(self, id, name, specialization):
        self.id = id
        self.name = name
        self.specialization = specialization
