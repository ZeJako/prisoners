class CBox:
    def __init__(self, p_iContent:int):
        self._iContent = p_iContent
        self._bClosed = True

    def fnOpen(self):
        if not self.bClosed:
            raise 'Already open'
        self._bClosed = False

    def fnClose(self):
        self._bClosed = True

    @property
    def iContent(self) -> int:
        if self.bClosed:
            raise Exception('Not open')
        return self._iContent

    @property
    def bClosed(self) -> bool:
        return self._bClosed

    @property
    def bOpened(self) -> bool:
        return not self._bClosed

