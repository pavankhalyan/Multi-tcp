import time 
import threading
from server import Server 


def main(): 
    server = Server(host="0.0.0.0" , port = 7000 ) 
    threading.Thread(target=server.start , daemon = True ).start() 

    try:
        while True : 
            msgs = server.get_mess() 
            for m in msgs: 
                print("message:",m.decode('utf-8')) 
            time.sleep(1)
            
    except KeyboardInterrupt : 
        print("shutting down.. ")

if __name__ == "__main__" : 
    main()