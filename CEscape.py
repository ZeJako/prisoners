import logging
from CRoom import CRoom
from CPrisoner import CPrisoner

logger = logging.getLogger(__name__)

class CEscape:
    def __init__(self, p_iNbPrisoners: int = 100):
        self._iNbPrisoners = p_iNbPrisoners
        self._zeRoom = CRoom(self._iNbPrisoners)

    def fnEscape(self) -> bool:
        logger.info(" Starting escapes")
        for iNoPrisoner in range(1, self._iNbPrisoners+1):
            aPrisoner = CPrisoner(iNoPrisoner)
            self._zeRoom.fnCloseBoxes()
            if not aPrisoner.fnEscape(self._zeRoom):
                logger.info(f' Escape failed for prisoner #{iNoPrisoner}')
                return False
        logger.info(f' All escapes successful')
        return True
