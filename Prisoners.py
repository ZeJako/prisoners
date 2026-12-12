import random

g_iNb = 100


def fnTryCase():


    def fnFillBoxes():
        """
        Create a array representing the iNb boxes content
        Each box will contain an UNIQUE number in 1..iNb

        :return: the filled array
        """

        # Fill the array with 1..iNb
        taBoxes = list(range(1, g_iNb + 1))

        # shuffle it
        random.shuffle(taBoxes)

        # For test...
        # taBoxes = [8, 10, 2, 9, 6, 1 , 7,4, 3 ,5]

        return taBoxes

    def fnPrisonerChoice(p_iNoPrisoner):

        # Set of not opened boxes
        closeBoxes = set(range(1, g_iNb + 1))

        def fnStartLoop(p_iNoBox = 0):
            iNbOpenBoxes = g_iNb - len(closeBoxes)

            if iNbOpenBoxes == g_iNb/2:
                return False

            # Keep track of the loop
            loopBoxes = set()

            # Choose initial box (either p_iNoBox, or a random one in closeBoxes
            iNoBox = p_iNoBox
            if iNoBox == 0:
                # Pick a random close box
                iNoBox = random.sample(list(closeBoxes), 1)[0]

            # Remove iNoBox from closeBoxes
            closeBoxes.remove(iNoBox)

            # Append box to loopBoxes
            loopBoxes.add(iNoBox)

            # Read box content
            iTicket = g_taBoxes[iNoBox - 1]

            # Found the right one ?
            if iTicket == p_iNoBox:
                # Bingo !
                return True

            # Loop
            while True:
                if iTicket in loopBoxes:
                    return False

                iNbOpenBoxes = g_iNb - len(closeBoxes)

                if iNbOpenBoxes == g_iNb / 2:
                    return False

                # Check the box n° iTicket is close
                if iTicket not in closeBoxes:
                    raise "ERROR"

                closeBoxes.remove(iTicket)

                loopBoxes.add(iTicket)

                iTicket = g_taBoxes[iTicket - 1]

                if iTicket == p_iNoBox:
                    # Bingo !
                    return True

        # Main fnPrisonerChoice

        if fnStartLoop(p_iNoPrisoner):
            return True

        while True:
            iNbOpenBoxes = g_iNb - len(closeBoxes)

            if iNbOpenBoxes == g_iNb / 2:
                return False

            if fnStartLoop(0):
                return True

    g_taBoxes = fnFillBoxes()

    for iNoPrisoner in range(1, g_iNb + 1):
        if not fnPrisonerChoice(iNoPrisoner):
            return False
        return True


iNbOK =0
iNbKO = 0
for i in range(1, 101):
    if fnTryCase():
        iNbOK += 1
    else:
        iNbKO += 1

print(iNbOK, iNbKO)




