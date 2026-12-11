class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.m_score1 = 0
        self.m_score2 = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.m_score1 = self.m_score1 + 1
        elif player_name == self.player2_name:
            self.m_score2 = self.m_score2 + 1
        else:
            return "Player not found, point not added"

    def check_deuce(self):    
        if self.m_score1 > 2:
            return True
        return False

    def get_term(self, score):
        terms = {
            0: "Love",
            1: "Fifteen",
            2: "Thirty",
            3: "Forty"
        }
        return terms[score]

    def generate_tie(self):
        score = ""
        score += self.get_term(self.m_score1)
        score += "-All"
        return score
    
    def check_win(self):
        if self.m_score1 > self.m_score2 + 1:
            return self.player1_name
        if self.m_score2 > self.m_score1 + 1:
            return self.player2_name
        return None

    def generate_win(self):
        score = "Win for "
        winner = self.check_win()
        score += f"{winner}"
        return score

    def check_advantage(self):
        if self.m_score1 > self.m_score2:
            return self.player1_name
        return self.player2_name

    def generate_advantage(self):
        score = "Advantage "
        score += self.check_advantage()
        return score

    def generate_score(self):
        score = self.get_term(self.m_score1)
        score += "-"
        score += self.get_term(self.m_score2)
        return score

    def get_score(self):
        if self.m_score1 == self.m_score2:
            if self.check_deuce():
                return "Deuce"
            else:
                return self.generate_tie()
        
        if max(self.m_score1, self.m_score2) > 3:
            if self.check_win():
                return self.generate_win()
            return self.generate_advantage()
        
        return self.generate_score()
