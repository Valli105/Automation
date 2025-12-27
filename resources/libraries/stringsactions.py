import os
import re
from datetime import datetime
def diff_month(d1, d2):
    return (d1.year - d2.year) * 12 + d1.month - d2.month

def getdays(mvals, yvals):
    leapval = is_leap_year(yvals)
    mvals = str(mvals)

    if mvals in ['01', '03', '05', '07', '08', '10', '12']:
        return 31
    if mvals in ['04', '06', '09', '11']:
        return 30
    if mvals == '02' and leapval:
        return 29
    else:
        return 28

def is_leap_year(year):
    year = int(year)
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def converttostr(lsstr):
    new=''
    for x in lsstr:
        new += x
    return new

class stringsactions:
    def getlast2words(self, stringval):
        j=strringval.split('(EG')
        string=j[0]
        stringval1=string.replace('?', '')
        i=strval1.split()
        reqstr= i[-2]+ ' '+i[-1]
        return reqstr

    def checktext(self, string1, string2):
        posval = string1.find(string2)
        return posval

    def extracttext(self, string, starttxt, lenth):
        string=string.strip()
        lenth=int(lenth)
        posval = string.find(starttxt)
        posval = posval+len(starttxt)
        txtval = string[posval:posval+lenth]
        return txtval

    def getnumericfromstr(self,string):
        numbers = re.findall('\d+',string)
        return numbers

    def checkmask(self, string, starttxt, lasttxt, lenth):
        lenth=int(lenth)
        starttxt=int(starttxt)
        lasttxt=int(lasttxt)
        startvalchk = string[:starttxt]
        lastvalchk = string[-lasttxt:]
        posval = string.find(startvalchk)
        posval = posval+len(startvalchk)
        masktxtval = string[posval:posval+lenth]
        if startvalchk.isdigit() and lastvalchk.isdigit() and masktxtval=='******':
            return True
        else:
            return False

    def generatequeriesforts(self, qrystring, fromval, toval, whereval):
        fromval = fromval.replace(' ','')
        toval = toval.replace(' ','')
        whereval = whereval.replace('|','=')
        fromchk=fromval[:6]
        tochk=toval[:6]
        if fromchk==tochk:
            strval1=qrystring.replace('<wherclses>',wherecls)
            strval2=strval1.replace('<yearmonth>',fromchk)
            strval3=strval2.replace('<fromyearmonthdate>',fromval+'%')
            strval4=strval3.replace('<toyearmonthdate>',toval+'%')
            return strval4
        else:
            if fromval[4:5]==0:
                fromval1= fromval1[:4]+ ', '+fromval[5:6]
            else:
                fromval1= fromval1[:4]+ ', '+fromval[4:6]


            if fromval[6:7]==0:
                fromval1= fromval1+ ', '+fromval[7:8]
            else:
                fromval1= fromval1+ ', '+fromval[6:8]

            if toval[4:5]==0:
                toval1= toval1[:4]+ ', '+toval[5:6]
            else:
                toval1= toval1[:4]+ ', '+toval[4:6]

            if toval[6:7]==0:
                toval1= toval1+ ', '+toval[7:8]
            else:
                toval1= toval1+ ', '+toval[6:8]

        totalval1= datetime.strptime(str(toval1), "%Y,%m,%d").date()
        fromval1= datetime.strptime(str(fromval1), "%Y,%m,%d").date()
        monthdiffval = diff_month(totalval1, fromval1)

        if monthdiffval==1:
            tomval=getdays(fromval[4:6], fromval[:4])
            tomnendval=str(fromval[:4])+str(fromval[4:6]) + str(tomval)


