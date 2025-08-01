import socket 
import threading 

class Server: 
    def __init__(self,host , port):
        self.address = (host , port) 
        self.msg_q = [] 
        self.running = True 
        self.lock = threading.Lock() 

    def start(self): 
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener : 
            listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
            listener.bind(self.address) 
            listener.listen() 
            print(f"it is listening {self.address}")
            while self.running: 
                try: 
                    con , adr = listener.accept() 
                    print(f"connection is accepted from {adr}")  
                    threading.Thread(target=self.read_loop, args=(con,), daemon=True).start()
                except Exception as e : 
                    print(f"the connections is error : {e}")
    def read_loop(self, con): 
        with con: 
            while True: 
                try: 
                    data = con.recv(1024) 
                    if not data: 
                        break 
                    with self.lock: 
                        self.msg_q.append(data) 
                except Exception as e : 
                    print(f"error msg: {e}") 
    
    def get_mess(Self): 
         with Self.lock: 
             msgs = Self.msg_q.copy() 
             Self.msg_q.clear() 
             return msgs 
         