########################################
# request.get_Headers() -> POINTER(ICoreWebView2HttpRequestHeaders)
########################################
def headers_to_string(http_request_headers):
    headers = []
    it = http_request_headers.GetIterator()
    if it.get_HasCurrentHeader():
        while True:
            k, v = it.GetCurrentHeader()
            headers.append(f'{k}: {v}')
            if not it.MoveNext():
                break
    return '\r\n'.join(headers)

########################################
#
########################################
def parse_url_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    for line in lines[1:]:
        if line.startswith('URL='):
            return line[4:].rstrip()
