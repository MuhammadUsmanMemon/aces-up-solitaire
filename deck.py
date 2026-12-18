class Deck:
    ACE_HIGH = 14
    ACE_LOW = 1

    def __init__(self, acesHigh=True, jokers=False):
        '''
        Creates and shuffles a deck of cards.
        acesHigh (bool): True for high aces, False for low aces
        jokers (bool): True if jokers are included
        '''
        self.cardList = []
        self.currentIndex = 0

        suits = ["h", "d", "s", "c"]

        for suit in suits:
            for rank in range(2, 14):
                filename = "cards/" + str(rank) + suit + ".gif"
                self.cardList.append(Card(filename))

            if acesHigh:
                aceRank = self.ACE_HIGH
            else:
                aceRank = self.ACE_LOW

            filename = "cards/" + str(aceRank) + suit + ".gif"
            self.cardList.append(Card(filename))

        if jokers:
            self.cardList.append(Card("cards/0j.gif"))
            self.cardList.append(Card("cards/0j.gif"))

        self.shuffle()

    def getFullDeckSize(self):
        '''Returns the total number of cards as an int.'''
        return len(self.cardList)

    def shuffle(self):
        '''Shuffles the cards and resets the index to 0.'''
        random.shuffle(self.cardList)
        self.currentIndex = 0

    def dealCard(self):
        '''Returns the next Card and increases the index by 1.'''
        card = self.cardList[self.currentIndex]
        self.currentIndex += 1
        return card

    def isEmpty(self):
        '''Returns True if all cards are dealt, otherwise False.'''
        return self.currentIndex >= len(self.cardList)

    def getNumCardsLeft(self):
        '''Returns the number of remaining cards as an int.'''
        return len(self.cardList) - self.currentIndex

    def __str__(self):
        '''Returns a string of all cards, one on each line.'''
        result = ''
        for card in self.cardList:
            result = result + str(card) + '\n'
        return result