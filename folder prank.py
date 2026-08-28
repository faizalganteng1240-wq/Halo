import webbrowser
import time
import os

def bersihkan_layar():
	os.system('cls' if os.name == 'nt' else 'clear')
	
	
	for i in range (10, 0, -1):
		bersihkan_layar ()
		print(f"bersiap {i} detik lagi!")
		time.sleep(1)
		
		bersihkan_layar ()
		print ("BOOM! Membuka link...")
		
url ="https://vt.tiktok.com/ZSVs2eKcP/"
webbrowser.open(url)
		