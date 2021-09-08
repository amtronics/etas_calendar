
class HTMLEncoder ():
    def __init__(self) -> None:
        self._msg_string = ""       
        self._add_html_header ()

    def _add_html_header (self):
        self._msg_string += ""
        
    #getter
    def get_html (self):
        return self._msg_string


    def add_html_body (self, month_list):
        string_start = """ 
                <table>
                <td>
                <h3>Y1</h3>
                <table border="1">
                <thead>
                <tr>
                <th colspan="8">January</th>
                </tr>
                </thead>
                <thead>
                <tr>
                <th>Wk</th>
                <th>Mo</th>
                <th>Tu</th>
                <th>We</th>
                <th>Th</th>
                <th>Fr</th>
                <th>Sa</th>
                <th>Su</th>
                </tr>
                </thead>
                <tbody>
                <tr>        
                """
        
        string_mid = ''.join (["<td>{}</td> \r".format(i) for i in month_list])

        string_end = """
                </tr>
                </tbody>
                </table>
                </td>
                <td>
                <h3>Y2</h3>
                </td>
                <td>
                <h3>Y3</h3>
                </td>
                </table>
                """
        
        self._msg_string += (string_start + string_mid + string_end)


