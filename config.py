import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv('BOT_TOKEN', '')
tg_token = token

admin_ids_env = os.getenv('ADMIN_IDS', '')
admin_ids = [int(i) for i in admin_ids_env.split(',') if i.strip().isdigit()]

variables = ['+','-','*','/','2','3','log']

bd = {
	'host':os.getenv('DB_HOST', '127.0.0.1'),
	'user':os.getenv('DB_USER', ''),
	'password':os.getenv('DB_PASSWORD', ''),
	'database':os.getenv('DB_NAME', '')
}


def default_chat(chat_id):
	return [
		0,
		chat_id,
		1,
		50,
		0,
		{"disable":[]},
		0,
		5
	]
