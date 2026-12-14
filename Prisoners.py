import logging
from CEscape import CEscape

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(levelname)-5s %(name)-15s %(funcName)-15s %(message)s')
logger.info('Started')

iNbOK=0
iNbKO=0
for iNoEscape in range(1,101):
    aEscape = CEscape(100)
    if aEscape.fnEscape():
        iNbOK+=1
    else:
        iNbKO+=1

logger.info(f'OK: {iNbOK}/ KO: {iNbKO}')





