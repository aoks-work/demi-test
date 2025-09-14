# スプレッドシートの操作
import gspread
import os


def oauth_gSheet(sheet_id):
    '''
    spreadSheet認証
    '''
    dir_path = os.path.dirname(__file__)
    gc_outh = gspread.oauth(
            credentials_filename=os.path.join(dir_path,  "client_secret.json"), # 認証用のJSONファイル
            authorized_user_filename=os.path.join(dir_path, "authorized_user.json"), # 証明書の出力ファイル
            )
    return gc_outh

def open_gSheet(gc_outh, ws_name, sheet_id):
    '''
    シートを開く
    '''
    wb = gc_outh.open_by_key(sheet_id)
    ws = wb.worksheet(ws_name)
    return ws

# スプレッドシートに書き込み
def write_spreadSheet(ws, stream_number, week, streamer):
    ws.append_row([stream_number, week, streamer, ""])
