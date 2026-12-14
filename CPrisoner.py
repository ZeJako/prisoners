import logging

from CRoom import CRoom

logger = logging.getLogger(__name__)

class CPrisoner:
    def __init__(self, p_iNumber: int):
        self._iNumber = p_iNumber

    def fnLoop(self, p_aRoom: CRoom, p_iNoBox : int = 0) -> bool:

        iNoBox = p_iNoBox

        while True:
            # May I open a new box ?
            if not p_aRoom.canOpen:
                logger.debug(f"  Can't open new box...")
                return False

            # If already opened, we're looping
            # Just prevent coding errors !
            if p_aRoom.fnIsBoxOpened(iNoBox):
                logger.debug(f'Looping...')
                raise Exception('Looping')

            # Open box
            iNoTicket = p_aRoom.fnOpenBox(iNoBox)
            if iNoTicket == self._iNumber:
                logger.debug(f'Prisoner # {self._iNumber}: Escape succeeded')
                return True

            # Loop with iNoTicket
            iNoBox = iNoTicket

    def fnEscape(self, p_aRoom: CRoom) -> bool:

        logger.debug(f'Prisoner #{self._iNumber}')

        if self.fnLoop(p_aRoom, self._iNumber):
            return True

        return False
