import socket
import pyautogui
import webbrowser  

pyautogui.FAILSAFE = True

HOST = '0.0.0.0'
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"[*] Server started. Listening on port {PORT}...")
    print("[*] Waiting for commands from phone...")

    while True:
        client_socket, client_address = server_socket.accept()
        try:
            data = client_socket.recv(1024)
            if data:
                mesaj = data.decode('utf-8').strip()
                print(f"-> INCOMING COMMAND: {mesaj}")
                
                if mesaj == "UP":
                    pyautogui.press('up')
                elif mesaj == "DOWN":
                    pyautogui.press('down')
                elif mesaj == "LEFT":
                    pyautogui.press('left')
                elif mesaj == "RIGHT":
                    pyautogui.press('right')
                elif mesaj == "ENTER":
                    pyautogui.press('enter')
                elif mesaj == "BACK":
                    pyautogui.press('esc')
                elif mesaj == "VOL_UP":
                    pyautogui.press('volumeup')
                elif mesaj == "VOL_DOWN":
                    pyautogui.press('volumedown')
                elif mesaj == "BACKSPACE":
                    pyautogui.press('backspace')
                elif mesaj == "OPEN_YOUTUBE_TV":
                    # Telefonda YT TV tuşuna basıldığında doğrudan YouTube TV'yi açar
                    webbrowser.open("https://www.youtube.com/tv")
                elif mesaj.startswith("TEXT:"):
                    yazi = mesaj.replace("TEXT:", "", 1)
                    pyautogui.write(yazi)
                    
        except Exception as e:
            print(f"[!] Error: {e}")
        finally:
            client_socket.close()

except KeyboardInterrupt:
    print("\n[*] Server closed.")
finally:
    server_socket.close()
