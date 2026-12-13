from matchers import All, Or, And, Not, PlaysIn, HasAtLeast, HasFewerThan

class QueryBuilder:
    def __init__(self, matcher=And):
        self.matcher = matcher

    def build(self):
        return self._create_match
    
    def has_at_least(self, value, attr):
        return QueryBuilder(And(self._create_match, HasAtLeast(value, attr)))
    
    def has_fewer_than(self, value, attr):
        return QueryBuilder(And(self._create_match, HasFewerThan(value, attr)))
    
    def plays_in(self, team):
        return QueryBuilder(And(self._create_match, PlaysIn(team)))