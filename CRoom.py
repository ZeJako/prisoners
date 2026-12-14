import random
import logging

logger = logging.getLogger(__name__)

from CBox import CBox

class CRoom:
    def __init__(self,p_iNbBoxes:int):
        self._taBoxes: list[CBox] = []
        self._iNbBoxes = p_iNbBoxes

        # Create an array with 1.._iNbBoxes
        taBoxes = list(range(1, self._iNbBoxes + 1))
        # shuffle it
        random.seed()
        random.shuffle(taBoxes)

        # Create _iNbBoxes containing a number from 1.._iNbBoxes, picked in taBoxes
        for iNoBox in range(0, self._iNbBoxes):
            self._taBoxes.append(CBox(taBoxes[iNoBox]))

    @property
    def iNbOpened(self) -> int:
        def fnIsOpen(aBox):
            return aBox.bOpened
        taOpenBoxes = list(filter(fnIsOpen, self._taBoxes))
        iNbOpenedBoxes = len(taOpenBoxes)
        logger.debug(f'  {iNbOpenedBoxes} open boxes')
        return iNbOpenedBoxes

    @property
    def iNbClosed(self) -> int:
        return self._iNbBoxes - self.iNbOpened

    @property
    def canOpen(self) -> bool:
        return self.iNbOpened < self._iNbBoxes/2

    def fnIsBoxOpened(self, p_iNoBox: int) -> bool:
        return self._taBoxes[p_iNoBox - 1].bOpened

    def fnOpenBox(self, p_iNoBox:int) -> int:
        if not self.canOpen:
            raise Exception('Can not open box')
        logger.debug(f"  Opening box #{p_iNoBox}")
        self._taBoxes[p_iNoBox - 1].fnOpen()
        iContent=self._taBoxes[p_iNoBox - 1].iContent
        logger.debug(f'  Box #{p_iNoBox}: {iContent}')
        return iContent

    def fnCloseBoxes(self) -> None:
        for iNoBox in range(1, self._iNbBoxes +1):
            self._taBoxes[iNoBox - 1].fnClose()




