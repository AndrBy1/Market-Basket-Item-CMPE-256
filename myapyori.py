

class apriori:
    def __init__(self, min_support=0.5, min_confidence=0.5, min_lift=1.2, min_length=1):
        self.min_support = min_support
        self.min_confidence = min_confidence
        self.min_lift = min_lift
        self.min_length = min_length

    def support(self, contain_both, total_transactions):
        return contain_both / total_transactions

    def confidence(self, contain_both, contain_a):
        return contain_both / contain_a

