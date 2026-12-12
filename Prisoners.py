from CEscape import CEscape

iNbOK=0
iNbKO=0
for iNoEscape in range(1,101):
    aEscape = CEscape(100)
    if aEscape.fnEscape():
        iNbOK+=1
    else:
        iNbKO+=1
print(f'OK: {iNbOK}/ KO: {iNbKO}')





