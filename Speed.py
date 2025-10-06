import random
import sys
import time
from inputimeout import inputimeout, TimeoutOccurred

def ConvertCard(card):
    CardString = str(card)
    if CardString.isalpha():
        if card.lower() == "a":
            return 1
        if card.lower() == "j":
            return 11
        if card.lower() == "q":
            return 12
        if card.lower() == "k":
            return 13
    if CardString.isnumeric():
        if card > 1 and card < 11:
            return int(card)
    return -999

def GameSetup(Level):
    for num in range(0,52):
        RandCard = random.choice(CardList)
        
        if num < 20:
            PDeck.append(RandCard)
        elif num < 40:
            CDeck.append(RandCard)
        else:
            TieDeck.append(RandCard)

        CardList.remove(RandCard)

    global LowerLim
    global UpperLim

    if not(str(Level).isnumeric()):
        LowerLim = 10
        UpperLim = 15

    if Level<=10 and Level > 0:
        LowerLim = 11 - Level
        UpperLim = 16 - Level
    elif Level>10 and Level<=15:
        LowerLim = 1
        UpperLim = 16 - Level
    else:
        LowerLim = 10
        UpperLim = 15

def TimerCalc(CanPlay):
    if CanPlay == 0: 
        return random.randint(LowerLim, UpperLim)
    elif CanPlay == 1:
        return sys.maxsize

def HandCheck(Hand, Card):
    InHand = False
    for num in Hand:
        if Card == ConvertCard(num):
            InHand = True

    IsOnTable1 = False
    IsOnTable2 = False

    if (Card + 1 == ConvertCard(OnTable[0]) or Card - 1 == ConvertCard(OnTable[0])) or (Card +12 == ConvertCard(OnTable[0]) or Card - 12 == ConvertCard(OnTable[0])):
        IsOnTable1 = True
    if (Card + 1 == ConvertCard(OnTable[1]) or Card - 1 == ConvertCard(OnTable[1])) or (Card +12 == ConvertCard(OnTable[1]) or Card - 12 == ConvertCard(OnTable[1])):
        IsOnTable2 = True
    if InHand:
        return (IsOnTable1 , IsOnTable2)
    return (False, False)

def PlaceCard(Hand, Deck, Card, DeckState):
    if DeckState[0]:
        CardList.append(OnTable[0])
        OnTable.pop(0)
        OnTable.insert(0,Card)
    elif DeckState[1]:
        CardList.append(OnTable[1])
        OnTable.pop(1)
        OnTable.append(Card)
    Hand.remove(Card)
    if len(Deck) > 0:
        Hand.append(Deck[0])
        Deck.pop(0)

CA = [" ____________ ", "|A           |", "|            |", "|     /\\     |", "|    /  \\    |", "|   /    \\   |", "|   \\    /   |", "|    \\  /    |", "|     \\/     |", "|            |", "|           A|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C2 = [" ____________ ", "|2           |", "|            |", "|     /\\     |", "|     \\/     |", "|            |", "|            |", "|     /\\     |", "|     \\/     |", "|            |", "|           2|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C3 = [" ____________ ", "|3           |", "|     /\\     |", "|     \\/     |", "|            |", "|     /\\     |", "|     \\/     |", "|            |", "|     /\\     |", "|     \\/     |", "|           3|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C4 = [" ____________ ", "|4           |", "|            |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|            |", "|            |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|            |", "|           4|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C5 = [" ____________ ", "|5           |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|            |", "|     /\\     |", "|     \\/     |", "|            |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|           5|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C6 = [" ____________ ", "|6           |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|            |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|            |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|           6|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C7 = [" ____________ ", "|7           |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|            |", "|  /\\ /\\ /\\  |", "|  \\/ \\/ \\/  |", "|            |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|           7|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C8 = [" ____________ ", "|8           |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|           8|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C9 = [" ____________ ", "|9           |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|  /\\    /\\  |", "|  \\/ /\\ \\/  |", "|  /\\ \\/ /\\  |", "|  \\/    \\/  |", "|  /\\    /\\  |", "|  \\/    \\/  |", "|           9|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
C10= [" ____________ ", "|10          |", "|  /\\    /\\  |", "|  \\/ /\\ \\/  |", "|  /\\ \\/ /\\  |", "|  \\/    \\/  |", "|  /\\    /\\  |", "|  \\/ /\\ \\/  |", "|  /\\ \\/ /\\  |", "|  \\/    \\/  |", "|          10|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
CJ = [" ____________ ", "|J__________||", "||/\\ \\___/ /||", "||\\/ /oo\\\\<|||", "||\\__/\\‾/\\_E||", "|||  |/‾// |||", "||| //_/|  |||", "||3‾\\/_\\/‾‾\\||", "|||>\\\\oo/ /\\||", "||/ /‾‾‾\\ \\/||", "| ‾‾‾‾‾‾‾‾‾‾J|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
CQ = [" ____________ ", "|Q__________||", "||/\\  |/\\\\ |||", "||\\/  |OO\\\\|||", "||# _/ \\‾/_|||", "||3/|---‾/ _||", "||‾ /_---|/E||", "|||‾/_\\ /‾ #||", "|||\\\\OO|  /\\||", "||| \\\\/|  \\/||", "| ‾‾‾‾‾‾‾‾‾‾Q|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
CK = [" ____________ ", "|K__________||", "||/\\ \\___/ /||", "||\\/ /o ||(|||", "||M__//  \\_|||", "||// |---/\\\\||", "||\\\\/---| //||", "|||‾\\  //‾‾W||", "|||)|| o/ /\\||", "||/ /‾‾‾\\ \\/||", "| ‾‾‾‾‾‾‾‾‾‾K|", " ‾‾‾‾‾‾‾‾‾‾‾‾ "]
DrawList = [CA,C2,C3,C4,C5,C6,C7,C8,C9,C10,CJ,CQ,CK]

def DrawCard(Cards):

    for num in range(0, 12):
        Line = ""
        for Card in Cards:
            GrabList = DrawList[ConvertCard(Card)-1]
            Line = Line + GrabList[num]
        print(Line)

TitleAn = ["                                      _____________________   ________________            __________________________  __________________________  _____________          ","                  -----------------__/                     | /                \\_         /                         / /                         / /             \\_           ","                 ----------------_/                       / /                   \\       /                         / /                         / /                \\_        ","                ---------------_/        ________________/ /      ________       \\     /      ___________________/ /      ___________________/ /      ______       \\      ","               ---------------/       __/                 /      /        \\       |   /      /                    /      /                    /      /      \\       \\    ","              ---------------/      _/                   /      /          |      |  /      /                    /      /                    /      /        \\       |  ","             ---------------/      /                    /      /         _/       / /      /                    /      /                    /      /          |      | ","            ---------------|      |                    /      /_________/       _/ /      /                    /      /                    /      /           |      |","           ----------------|       \\_______           /                      __/  /      /__________________  /      /__________________  /      /           /      /","          ------------------\\              \\_        /                   ___/    /                         / /                         / /      /           /      /","         --------------------\\_              \\      /      _____________/       /                         / /                         / /      /           /      /","        -----------------------\\_______       \\    /      /                    /      ___________________/ /      ___________________/ /      /           /      /","       --------------------------------\\       |  /      /                    /      /                    /      /                    /      /           /      /","      ----------------------------------|      | /      /                    /      /                    /      /                    /      /           /      /","     ---------------------------------_/      / /      /                    /      /                    /      /                    /      /         __/      /","    -------------------------------__/       / /      /                    /      /                    /      /                    /      /       __/       _/","   ---------------________________/        _/ /      /                    /      /__________________  /      /__________________  /      /_______/       __/ ","  ---------------/                       _/  /      /                    /                         / /                         / /                    __/   "," ---------------/                     __/   /      /                    /                         / /                         / /                  __/     ","---------------|_____________________/     /______/                    /_________________________/ /_________________________/ /__________________/  "]

for num in range(0,len(TitleAn[0])):
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
    for thing in range(0,len(TitleAn)):
        print((TitleAn[thing])[len(TitleAn[0])-1-num:len(TitleAn[0])-1])
    print("\n\n\n\n\n\n\n\n\n\n")
    time.sleep(0.01)

Game = True
while Game:
    CardList = ["A","A","A","A",2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,6,6,6,6,7,7,7,7,8,8,8,8,9,9,9,9,10,10,10,10,"J","J","J","J","Q","Q","Q","Q","K","K","K","K"]
    PDeck = []
    CDeck = []
    PHand = []
    CHand = []
    TieDeck = []
    OnTable = []

    Difficulty = int(input("Choose The Computer Difficulty(1-15)"))
    GameSetup(Difficulty)  
    for num in range(0,5):
        PHand.append(PDeck[0])
        PDeck.pop(0)
        CHand.append(CDeck[0])
        CDeck.pop(0)
        time.sleep(0.5)
        print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
        DrawCard(PHand)
    OnTable = TieDeck[0:2]
    TieDeck.pop(0)
    TieDeck.pop(0)
    while len(PHand) > 0 and len(CHand) > 0:
        print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
        DrawCard(OnTable)
        DrawCard(PHand)
        CPlayCards = []
        CPlayStates = []
        CPlay = 0
        PPlay = 0
        for num in range(0,len(CHand)):
            CCard = ConvertCard(CHand[num])
            CCheckVal = HandCheck(CHand, CCard)

            if CCheckVal[0] or CCheckVal[1]:
                CPlay = CPlay+1
                CPlayCards.append(CHand[num])
                CPlayStates.append(CCheckVal)
        for num in range(0, len(PHand)):
            PCard = ConvertCard(PHand[num])
            PCheckVal = HandCheck(PHand, PCard)
            
            if PCheckVal[0] or PCheckVal[1]:
                PPlay = PPlay+1
        x = 0
        if PPlay > 0 and CPlay == 0:
            x = 1
        try:
            PTurn = inputimeout(prompt="", timeout=TimerCalc(x))
        except TimeoutOccurred:
            PTurn = "-999"
        if PTurn.isnumeric(): 
            PTurn = int(PTurn)
        else:
            PTurn = PTurn.upper()
        PCard = ConvertCard(PTurn)
        CheckVal = HandCheck(PHand, PCard)
        if CheckVal[0] or CheckVal[1]:
            if CheckVal[0] and CheckVal[1]:
                PossPlacement = input("Left Stack or right stack(L or R): ")
                if PossPlacement.lower() == "l":
                    PlaceCard(PHand, PDeck, PTurn, (True,False))
                else:
                    PlaceCard(PHand, PDeck, PTurn, (False,True))
            else:
                PlaceCard(PHand, PDeck, PTurn, CheckVal)
        elif CPlay > 0:
            Moves = random.randint(0,len(CPlayCards)-1)
            CPlayCard = CPlayCards[Moves]
            CPlayState = CPlayStates[Moves]
            if CPlayState[0] and CPlayState[1]:
                PossPlacement = random.randint(0,1)
                if PossPlacement == 0:
                    PlaceCard(CHand, CDeck, CPlayCard, (True,False))
                else:
                    PlaceCard(CHand, CDeck, CPlayCard, (False,True))
            else:
                PlaceCard(CHand, CDeck, CPlayCard, CPlayState)
        elif PPlay > 0:
            print()        
        else:
            print("No one can go, Changing top Cards")
            time.sleep(2)
            if len(TieDeck) == 0:
                TieDeck = CardList
            
            OnTable = TieDeck[0:2]
            TieDeck.pop(0)
            TieDeck.pop(0)
    if len(PHand) == 0:
        Win = ["____           ____                                                              ___           ___          ___                            ","\\   \\         /   /                                                             |   |         |   |        /   \\                           "," \\   \\       /   /                                                              |   |         |   |        \\___/                           ","  \\   \\     /   /         _______        ___           ___                      |   |         |   |         ___          ___  _______      ","   \\   \\   /   /       __/       \\__    |   |         |   |                     |   |         |   |        |   |        |   |/       \\__   ","    \\   \\ /   /      _/     ___     \\_  |   |         |   |                     \\   \\   ___   /   /        |   |        |       ___     \\_ ","     \\   V   /      /     _/   \\_     \\ |   |         |   |                      |   | |   | |   |         |   |        |     _/   \\_     \\","      \\     /       |    /       \\    | |   |         |   |                      |   | |   | |   |         |   |        |    /       \\    |","       |   |        |   |         |   | |   |         |   |                      |   | |   | |   |         |   |        |   |         |   |","       |   |        |   |         |   | |   |         |   |                      \\   \\ /   \\ /   /         |   |        |   |         |   |","       |   |        |    \\_     _/    | |    \\_     _/    |                       |   |     |   |          |   |        |   |         |   |","       |   |        \\_     \\___/     _/ \\_     \\___/     _/                       |      _      |          |   |        |   |         |   |","       |   |          \\__         __/     \\__         __/                         |     / \\     |          |   |        |   |         |   |","       |___|             \\_______/           \\_______/                            \\____|   |____/          |___|        |___|         |___|"]
        for Line in Win: 
            LineLen = len(Line)
            print((" "*23) + Line)
    else:
        Lose = ["____           ____                                                              ___                                                                          ", "\\   \\         /   /                                                             |   |                                                                          ", " \\   \\       /   /                                                              |   |                                                                          ", "  \\   \\     /   /         _______        ___           ___                      |   |                     _______            _____________        _______      ", "   \\   \\   /   /       __/       \\__    |   |         |   |                     |   |                  __/       \\__      __/             |    __/       \\__   ", "    \\   \\ /   /      _/     ___     \\_  |   |         |   |                     |   |                _/     ___     \\_   /    ____________|  _/    _____    \\_ ", "     \\   V   /      /     _/   \\_     \\ |   |         |   |                     |   |               /     _/   \\_     \\ |    /              /     /_____\\     \\", "      \\     /       |    /       \\    | |   |         |   |                     |   |               |    /       \\    | |    \\________      |                 |", "       |   |        |   |         |   | |   |         |   |                     |   |               |   |         |   |  \\__          \\__   |    _____________/", "       |   |        |   |         |   | |   |         |   |                     |   |               |   |         |   |     \\________    \\  |   |              ", "       |   |        |    \\_     _/    | |    \\_     _/    |                     |   |               |    \\_     _/    |              \\    | |    \\_     _____  ", "       |   |        \\_     \\___/     _/ \\_     \\___/     _/                     |   |_____________  \\_     \\___/     _/  ____________/    | \\_     \\___/     | ", "       |   |          \\__         __/     \\__         __/                       |                 |   \\__         __/   |              __/    \\__         __/  ", "       |___|             \\_______/           \\_______/                          |_________________|      \\_______/      |_____________/          \\_______/     "]
        for Line in Lose:
            LineLen = len(Line)
            print((" "*13) + Line)
    time.sleep(2)
    Play = input("Do you want to play again?(y/n): ")
    if Play.lower() == "n" or Play.lower == "no":
        Game = False
                
