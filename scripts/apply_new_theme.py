import requests
import json
import time

def get_access_token():
    token_file = '/home/zentop/.google_workspace_mcp/credentials/rukmangadan.d@gmail.com.json'
    with open(token_file) as f:
        token_data = json.load(f)

    res = requests.post(
        token_data['token_uri'],
        data={
            'client_id': token_data['client_id'],
            'client_secret': token_data['client_secret'],
            'refresh_token': token_data['refresh_token'],
            'grant_type': 'refresh_token'
        },
        timeout=10
    )
    res_json = res.json()
    if 'access_token' in res_json:
        return res_json['access_token']
    else:
        raise Exception(f"Token refresh failed: {res_json}")

def execute_batch(pres_id, headers, requests_list, chunk_size=200):
    for i in range(0, len(requests_list), chunk_size):
        chunk = requests_list[i:i + chunk_size]
        res = requests.post(
            f"https://slides.googleapis.com/v1/presentations/{pres_id}:batchUpdate",
            headers=headers,
            json={'requests': chunk}
        )
        if res.status_code != 200:
            print(f"Error in batch {i//chunk_size}: {res.status_code} - {res.text}")
            raise Exception(res.text)
        else:
            print(f"Successfully applied batch {i//chunk_size + 1}/{(len(requests_list)-1)//chunk_size + 1}")
        time.sleep(0.4)

def apply_new_theme():
    pres_id = '12w5qThV3tcr2ddNotPgr2FKko99BKYrAt_S5dOf8j0s'
    access_token = get_access_token()
    headers = {'Authorization': f'Bearer {access_token}'}

    # Fetch current presentation
    r = requests.get(f'https://slides.googleapis.com/v1/presentations/{pres_id}', headers=headers)
    pres_data = r.json()
    slides = pres_data.get('slides', [])
    print(f"Fetched {len(slides)} slides.")

    # Executive Navy & Royal Indigo Theme Colors:
    ROYAL_INDIGO = {'red': 0.102, 'green': 0.137, 'blue': 0.494}  # #1A237E
    NAVY_HEADER  = {'red': 0.051, 'green': 0.278, 'blue': 0.631}  # #0D47A1
    ICE_BLUE     = {'red': 0.922, 'green': 0.953, 'blue': 0.984}  # #EBF3FB
    WHITE        = {'red': 1.000, 'green': 1.000, 'blue': 1.000}  # #FFFFFF
    BLACK        = {'red': 0.000, 'green': 0.000, 'blue': 0.000}  # #000000

    requests_list = []

    for idx, slide in enumerate(slides):
        slide_num = idx + 1
        title_id = None
        table_elem = None

        for pe in slide.get('pageElements', []):
            if pe.get('shape', {}).get('placeholder', {}).get('type') == 'TITLE':
                title_id = pe['objectId']
            elif 'table' in pe:
                table_elem = pe

        # 1. Update Title Color to Royal Indigo
        if title_id:
            requests_list.append({
                'updateTextStyle': {
                    'objectId': title_id,
                    'textRange': {'type': 'ALL'},
                    'style': {
                        'foregroundColor': {'opaqueColor': {'rgbColor': ROYAL_INDIGO}},
                        'fontFamily': 'Arial',
                        'fontSize': {'magnitude': 20, 'unit': 'PT'},
                        'bold': True
                    },
                    'fields': 'foregroundColor,fontFamily,fontSize,bold'
                }
            })

        # 2. Update Table Colors
        if table_elem:
            table_id = table_elem['objectId']
            tbl = table_elem['table']
            num_rows = len(tbl['tableRows'])
            num_cols = len(tbl['tableColumns'])

            for r_idx, row in enumerate(tbl['tableRows']):
                for c_idx, cell in enumerate(row['tableCells']):
                    loc = cell.get('location', {})
                    act_r = loc.get('rowIndex', r_idx)
                    act_c = loc.get('columnIndex', c_idx)

                    is_header = (act_r == 0)
                    bg = NAVY_HEADER if is_header else (ICE_BLUE if act_r % 2 == 1 else WHITE)
                    fg = WHITE if is_header else BLACK
                    bold = True if is_header else (True if act_c == 0 and num_cols <= 4 else False)

                    # Update background fill
                    requests_list.append({
                        'updateTableCellProperties': {
                            'objectId': table_id,
                            'tableRange': {
                                'location': {'rowIndex': act_r, 'columnIndex': act_c},
                                'rowSpan': 1,
                                'columnSpan': 1
                            },
                            'tableCellProperties': {
                                'tableCellBackgroundFill': {
                                    'solidFill': {'color': {'rgbColor': bg}, 'alpha': 1.0}
                                }
                            },
                            'fields': 'tableCellBackgroundFill'
                        }
                    })

                    # Update text foreground color
                    txt = ''.join(te.get('textRun',{}).get('content','') for te in cell.get('text',{}).get('textElements',[])).strip()
                    if txt:
                        requests_list.append({
                            'updateTextStyle': {
                                'objectId': table_id,
                                'cellLocation': {'rowIndex': act_r, 'columnIndex': act_c},
                                'textRange': {'type': 'ALL'},
                                'style': {
                                    'foregroundColor': {'opaqueColor': {'rgbColor': fg}},
                                    'bold': bold,
                                    'fontFamily': 'Arial'
                                },
                                'fields': 'foregroundColor,bold,fontFamily'
                            }
                        })

    print(f"Total styling requests to apply: {len(requests_list)}")
    execute_batch(pres_id, headers, requests_list, chunk_size=250)
    print("New Executive Navy & Royal Indigo theme successfully applied to all slides!")

if __name__ == '__main__':
    apply_new_theme()
