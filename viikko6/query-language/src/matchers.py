class All:
    def test(self, player):
        return True

    def __str__(self):
        return "All"

class And:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        for matcher in self._matchers:
            if not matcher.test(player):
                return False

        return True

    def __str__(self):
        return f"And({", ".join([m for m in self._matchers])})"

class Or:
    def __init__(self, *matchers):
        self._matchers = matchers
    
    def test(self, player):
        for matcher in self._matchers:
            if matcher.test(player):
                return True
        
        return False

    def __str__(self):
        return f"And"

    def __str__(self):
        return f"Or({", ".join([m for m in self._matchers])})"

class Not:
    def __init__(self, matcher):
        self._matcher = matcher
    
    def test(self, player):
        return not self._matcher.test(player)
    
    def __str__(self):
        return f"Not({self._matcher})"

class PlaysIn:
    def __init__(self, team):
        self._team = team

    def test(self, player):
        return player.team == self._team
    
    def __str__(self):
        return f"Playsin({self._team})"

class HasAtLeast:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr

    def test(self, player):
        player_value = getattr(player, self._attr)

        return player_value >= self._value

    def __str__(self):
        return f"HasAtLeast({self._value}, {self._attr})"

class HasFewerThan:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr
        self._matcher = Not(HasAtLeast(value, attr))
    
    def test(self, player):
        return self._matcher.test(player)

    def __str__(self):
        return f"HasFewerThan({self._value}, {self._attr})"