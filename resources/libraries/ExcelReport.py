import os
import fnmatch
import datetime
from lxml import etree
from openpyxl import Workbook
from itertools import count
try:
    from itertools import izip
except ImportError:
    izip = zip

def save_test_result_to_excel_file():
    tc_name_list = []
    tc_status_list = []
    tc_error_list = []
    tc_tag_list = []
    tc_st_list = []
    tc_et_list = []

    xml_files = get_all_xml_files()
    for each_xml_file in xml_files:
        context = etree.iterparse(each_xml_file, events=('end',))
        for event, elem in context:
            if elem.tag == 'test':
                tc_name_attrib = elem.attrib['name']
                tc_name_list.append(tc_name_attrib)

                status_node = get_test_status_path(elem, tc_name_attrib)[0]
                tc_status_list.append(status_node.attrib.get('status'))
                tc_st_list.append(status_node.attrib.get('starttime'))
                tc_et_list.append(status_node.attrib.get('endtime'))
                tc_error_list.append(status_node.text)
                tc_tag_list.append(get_test_tags(elem, tc_name_attrib))

                elem.clear()
                while elem.getprevious() is not None:
                    del elem.getparent()[0]
        del context

    date_stamp = '{:%Y%m%d%H%M%S}'.format(datetime.datetime.now())
    result_file = 'test_result-' + date_stamp + '.xlsx'
    currval = os.getcwd()
    expval = currval.replace('resources\\libraries', 'ResultLogs')
    result_file = os.path.join(expval, result_file)

    wb = Workbook()
    ws = wb.active
    ws.title = "Sheet"

    ws['A1'] = 'TS_NO'
    ws['B1'] = 'TestScenarioDescription'
    ws['C1'] = 'ExpectedResult'
    ws['D1'] = 'ActualResult'
    ws['E1'] = 'Result'
    ws['F1'] = 'StartTime'
    ws['G1'] = 'EndTime'

    for i, name, status, error, tags, st, et in izip(
        count(), tc_name_list, tc_status_list, tc_error_list, tc_tag_list, tc_st_list, tc_et_list
    ):
        ws['A' + str(i+2)] = i+1
        ws['B' + str(i+2)] = name
        ws['E' + str(i+2)] = status
        ws['F' + str(i+2)] = st
        ws['G' + str(i+2)] = et

        expected = get_exp(', '.join(tags))
        ws['C' + str(i+2)] = expected

        if status == 'PASS':
            Actual = expected.replace(" should be ", " is ")
            ws['D' + str(i+2)] = Actual
        elif status == 'FAIL':
            ws['D' + str(i+2)] = error

    wb.save(filename=result_file)

def get_test_status_path(elem, tc_name_attrib):
    if "'" in tc_name_attrib:
        tc_name_quoted = '"%s"' % tc_name_attrib
        return elem.xpath("//test[@name=" + tc_name_quoted + "]/status")
    else:
        return elem.xpath("//test[@name='" + tc_name_attrib + "']/status")

def get_test_tags(elem, tc_name_attrib):
    if "'" in tc_name_attrib:
        tc_name_quoted = '"%s"' % tc_name_attrib
        return elem.xpath("//test[@name=" + tc_name_quoted + "]/tags/tag/text()")
    else:
        return elem.xpath("//test[@name='" + tc_name_attrib + "']/tags/tag/text()")

def get_all_xml_files():
    xml_files = []
    for root, dirnames, filenames in os.walk('..//'):
        for filename in fnmatch.filter(filenames, '*.xml'):
            xml_files.append(os.path.join(root, filename))
    return xml_files   # FIX: return outside loop

def get_exp(tg):
    expval = []
    stringToMatch = tg
    matchedLine = ''
    with open('testcasetemplate.csv', 'r') as file:
        for line in file:
            if stringToMatch in line:
                matchedLine = line
                break
    expval = matchedLine.split(',')
    rtnstrvl = expval[1] if len(expval) > 1 else ''
    return rtnstrvl

if __name__ == '__main__':
    save_test_result_to_excel_file()
