# file_manager.py
import json
import os
import io
from spreadsheet import Spreadsheet
from cell import Cell
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.http import MediaIoBaseUpload
import pickle

DRIVE_SCOPES = ['https://www.googleapis.com/auth/drive.file']


class FileManager:
    @staticmethod
    def save_local(spreadsheet, filename):
        data = {
            'rows': spreadsheet.rows,
            'cols': spreadsheet.cols,
            # Зберігаємо ТІЛЬКИ клітинки з непорожнім виразом
            'cells': {
                f"{r},{c}": cell.expression
                for (r, c), cell in spreadsheet.cells.items()
                if cell.expression.strip() != ""
            }
        }
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)
            return True
        except Exception as e:
            print(f"Save local error: {e}")
            return False

    @staticmethod
    def load_local(filename, spreadsheet):
        if not os.path.exists(filename):
            return False
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)

            spreadsheet.rows = data['rows']
            spreadsheet.cols = data['cols']

            # Створюємо всі клітинки (порожні за замовчуванням)
            spreadsheet.cells = {
                (i, j): Cell() for i in range(spreadsheet.rows) for j in range(spreadsheet.cols)
            }

            # Завантажуємо ТІЛЬКИ клітинки з непорожніми виразами
            for key, expr in data.get('cells', {}).items():
                expr = expr.strip()
                if not expr:  # Пропускаємо порожні рядки
                    continue
                r, c = map(int, key.split(','))
                if 0 <= r < spreadsheet.rows and 0 <= c < spreadsheet.cols:
                    spreadsheet.set_cell_expression(r, c, expr)
            return True
        except Exception as e:
            print(f"Load local error: {e}")
            return False

    @staticmethod
    def get_drive_service():
        creds = None
        token_file = 'token.json'
        if os.path.exists(token_file):
            with open(token_file, 'rb') as token:
                creds = pickle.load(token)
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists('client_secrets.json'):
                    raise FileNotFoundError("client_secrets.json not found. Download it from Google Cloud Console.")
                flow = InstalledAppFlow.from_client_secrets_file('client_secrets.json', DRIVE_SCOPES)
                creds = flow.run_local_server(port=0)
            with open(token_file, 'wb') as token:
                pickle.dump(creds, token)
        return build('drive', 'v3', credentials=creds)

    @staticmethod
    def save_to_drive(spreadsheet, filename):
        try:
            service = FileManager.get_drive_service()
            data = {
                'rows': spreadsheet.rows,
                'cols': spreadsheet.cols,
                'cells': {
                    f"{r},{c}": cell.expression
                    for (r, c), cell in spreadsheet.cells.items()
                    if cell.expression.strip() != ""
                }
            }
            json_bytes = json.dumps(data).encode('utf-8')
            media = MediaIoBaseUpload(io.BytesIO(json_bytes), mimetype='application/json')
            service.files().create(
                body={'name': filename, 'mimeType': 'application/json'},
                media_body=media,
                fields='id'
            ).execute()
            return True
        except FileNotFoundError as e:
            raise Exception("client_secrets.json not found. Download from Google Cloud Console.")
        except Exception as e:
            raise Exception(f"Google Drive save error: {str(e)}")

    @staticmethod
    def load_from_drive(file_id, spreadsheet):
        try:
            service = FileManager.get_drive_service()
            file_content = service.files().get_media(fileId=file_id).execute()
            data = json.loads(file_content.decode('utf-8'))

            spreadsheet.rows = data['rows']
            spreadsheet.cols = data['cols']
            spreadsheet.cells = {
                (i, j): Cell() for i in range(spreadsheet.rows) for j in range(spreadsheet.cols)
            }

            for key, expr in data.get('cells', {}).items():
                expr = expr.strip()
                if not expr:
                    continue
                r, c = map(int, key.split(','))
                if 0 <= r < spreadsheet.rows and 0 <= c < spreadsheet.cols:
                    spreadsheet.set_cell_expression(r, c, expr)
            return True
        except Exception as e:
            raise Exception(f"Google Drive load error: {str(e)}")

    @staticmethod
    def list_drive_files(service):
        try:
            result = service.files().list(
                pageSize=50,
                fields="files(id, name)",
                q="mimeType='application/json' and trashed=false"
            ).execute()
            items = result.get('files', [])
            return [(f['id'], f['name']) for f in items if f['name'].endswith('.json')]
        except Exception as e:
            print(f"List Drive files error: {e}")
            return []