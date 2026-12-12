from CRoom import CRoom
from CPrisoner import CPrisoner

class CEscape:
    def __init__(self, p_iNbPrisoners: int = 100):
        self._iNbPrisoners = p_iNbPrisoners
        self._zeRoom = CRoom(self._iNbPrisoners)

    def fnEscape(self) -> bool:
        for iNoPrisoner in range(1, self._iNbPrisoners+1):
            aPrisoner = CPrisoner(iNoPrisoner)
            self._zeRoom.fnCloseBoxes()
            if not aPrisoner.fnEscape(self._zeRoom):
                # print(f'Escape failed for prisoner #{iNoPrisoner}')
                return False

        return True
