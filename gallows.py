class Gallows():
    def __init__(self, difficult):
        self.difficult = difficult
        self.step = difficult
        self.condition = 0
        self.stages = {
             0:
             """
               
                  
               
               
               
               
               
            
            """,
            1:
            """
               
                  
               
               
               
               
               
            --------
            """,
            2:
            """
               
               |    
               |
               |
               |
               |
               |
            --------
            """,
            3:
            """
               ------
               |    
               |
               |
               |
               |
               |
            --------
            """,
            4:
            """
               ------
               |    |
               |
               |
               |
               |
               |
            --------
            """,
            5:
            """
               ------
               |    |
               |    O
               |
               |
               |
               |
            --------
            """,
            6:
            """
               ------
               |    |
               |    O
               |    |
               |
               |
               |
            --------
            """,
            7:
            """
               ------
               |    |
               |    O
               |   /|\\
               |
               |
               |
            --------
            """,
            8:
            """
               ------
               |    |
               |    O
               |   /|\\
               |
               |
               |
            --------
            """,
            9:
            """
               ------
               |    |
               |    O
               |   /|\\
               |   / \\
               |
               |
            --------
            """,
            10:
            """
               ------
               |    |
               |    O
               |   /|\\
               |   / \\
               |
               |
            --------
            """
        }
    def draw(self,mistakes):
        self.condition = mistakes*self.step
        if self.condition>=10:
            return self.stages[10]
        return self.stages[self.condition]