class Card:

    def __init__(self, filename):
        '''
        Creates a card with its image, rank and suit.
        filename (str): name of the image file
        '''
        self.image = Image(Point(0, 0), filename)
        cardName = filename.replace("cards/", "")
        cardName = cardName.replace(".gif", "")
        self.rank = int(cardName[:-1])
        self.suit = cardName[-1]

    def getRank(self):
        '''Returns the rank of the card as an int.'''
        return self.rank

    def getSuit(self):
        '''Returns the suit of the card as a string.'''
        return self.suit

    def getImage(self):
        '''Returns the Image object of the card.'''
        return self.image

    def draw(self, window):
        '''
        Draws the card.
        window (GraphWin): window to draw the card in
        '''
        self.image.draw(window)

    def undraw(self):
        '''Removes the card from the window.'''
        self.image.undraw()

    def move(self, dx, dy):
        '''
        Moves the card.
        dx (float): horizontal distance
        dy (float): vertical distance
        '''
        self.image.move(dx, dy)

    def containsPoint(self, point):
        '''
        Checks if a point is inside the card.
        point (Point): point to check
        Returns True if inside the card, otherwise False.
        '''
        center = self.image.getAnchor()
        halfWidth = self.image.getWidth() / 2
        halfHeight = self.image.getHeight() / 2

        if center.getX() - halfWidth <= point.getX() <= center.getX() + halfWidth:
            if center.getY() - halfHeight <= point.getY() <= center.getY() + halfHeight:
                return True

        return False

    def __str__(self):
        '''Returns a string with the suit, rank and center.'''
        return "suit = " + self.suit + ", rank = " + str(self.rank) + ", center = " + str(self.image.getAnchor())